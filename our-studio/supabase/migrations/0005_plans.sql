-- 우리 계획: 신년 목표 · 월간 계획 · 월말 결산.
-- 새 테이블만 추가합니다. 기존 아이디어·콘텐츠·승인 기록은 건드리지 않습니다. 여러 번 실행해도 안전합니다.

-- 1년 목표: 각자(personal) / 함께(shared) / 인스타 계정(account)
create table if not exists public.goals (
  id           uuid primary key default gen_random_uuid(),
  year         int not null check (year between 2000 and 2100),
  scope        text not null check (scope in ('personal', 'shared', 'account')),
  owner        uuid references public.members (user_id) on delete cascade,
  project_id   text references public.projects (id),
  title        text not null check (length(trim(title)) > 0),
  description  text not null default '',
  category     text not null default '',
  target_value numeric,
  current_value numeric,
  unit         text not null default '',
  status       text not null default 'active' check (status in ('active', 'done', 'dropped')),
  sort_order   double precision not null default extract(epoch from now()),
  created_by   uuid default auth.uid() references public.members (user_id) on delete set null,
  updated_by   uuid default auth.uid() references public.members (user_id) on delete set null,
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now(),
  constraint goals_owner_for_personal check (scope <> 'personal' or owner is not null),
  constraint goals_project_for_account check (scope <> 'account' or project_id is not null)
);
create index if not exists goals_year_idx on public.goals (year, scope);

-- 월간 계획 항목 (체크리스트). month = 'YYYY-MM'
create table if not exists public.plan_items (
  id          uuid primary key default gen_random_uuid(),
  month       text not null check (month ~ '^\d{4}-(0[1-9]|1[0-2])$'),
  scope       text not null check (scope in ('personal', 'shared', 'account')),
  owner       uuid references public.members (user_id) on delete cascade,
  project_id  text references public.projects (id),
  goal_id     uuid references public.goals (id) on delete set null,
  title       text not null check (length(trim(title)) > 0),
  done        boolean not null default false,
  done_at     timestamptz,
  done_by     uuid references public.members (user_id) on delete set null,
  sort_order  double precision not null default extract(epoch from now()),
  created_by  uuid default auth.uid() references public.members (user_id) on delete set null,
  updated_by  uuid default auth.uid() references public.members (user_id) on delete set null,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  constraint plan_items_owner_for_personal check (scope <> 'personal' or owner is not null)
);
create index if not exists plan_items_month_idx on public.plan_items (month);

-- 월말 결산: 사람마다 한 달에 하나
create table if not exists public.month_reviews (
  id          uuid primary key default gen_random_uuid(),
  month       text not null check (month ~ '^\d{4}-(0[1-9]|1[0-2])$'),
  author      uuid not null default auth.uid() references public.members (user_id) on delete cascade,
  good        text not null default '',
  regret      text not null default '',
  next        text not null default '',
  memory      text not null default '',
  to_partner  text not null default '',
  mood        smallint check (mood between 1 and 5),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  unique (month, author)
);

-- 이달의 사진·추억
create table if not exists public.month_photos (
  id           uuid primary key default gen_random_uuid(),
  month        text not null check (month ~ '^\d{4}-(0[1-9]|1[0-2])$'),
  storage_path text not null unique,
  thumb_path   text,
  mime_type    text not null default 'image/jpeg',
  width        int,
  height       int,
  caption      text not null default '',
  is_cover     boolean not null default false,
  uploaded_by  uuid default auth.uid() references public.members (user_id) on delete set null,
  created_at   timestamptz not null default now()
);
create index if not exists month_photos_month_idx on public.month_photos (month);

-- updated_at / done 기록
drop trigger if exists goals_touch on public.goals;
create trigger goals_touch before update on public.goals for each row execute function public.touch_updated_at();

create or replace function public.plan_items_touch()
returns trigger
language plpgsql
as $$
begin
  new.updated_at := now();
  if auth.uid() is not null then new.updated_by := auth.uid(); end if;
  if new.done and not coalesce(old.done, false) then
    new.done_at := now();
    new.done_by := coalesce(auth.uid(), new.updated_by);
  elsif not new.done then
    new.done_at := null;
    new.done_by := null;
  end if;
  return new;
end;
$$;
drop trigger if exists plan_items_touch on public.plan_items;
create trigger plan_items_touch before update on public.plan_items for each row execute function public.plan_items_touch();

create or replace function public.month_reviews_touch()
returns trigger
language plpgsql
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;
drop trigger if exists month_reviews_touch on public.month_reviews;
create trigger month_reviews_touch before update on public.month_reviews for each row execute function public.month_reviews_touch();

-- RLS: 멤버만. 결산은 본인 것만 쓰고, 둘 다 읽을 수 있음
alter table public.goals enable row level security;
alter table public.plan_items enable row level security;
alter table public.month_reviews enable row level security;
alter table public.month_photos enable row level security;

drop policy if exists goals_members_all on public.goals;
create policy goals_members_all on public.goals for all using (public.is_member()) with check (public.is_member());
drop policy if exists plan_items_members_all on public.plan_items;
create policy plan_items_members_all on public.plan_items for all using (public.is_member()) with check (public.is_member());
drop policy if exists month_photos_members_all on public.month_photos;
create policy month_photos_members_all on public.month_photos for all using (public.is_member()) with check (public.is_member());

drop policy if exists month_reviews_read on public.month_reviews;
create policy month_reviews_read on public.month_reviews for select using (public.is_member());
drop policy if exists month_reviews_write on public.month_reviews;
create policy month_reviews_write on public.month_reviews for insert with check (public.is_member() and author = auth.uid());
drop policy if exists month_reviews_update on public.month_reviews;
create policy month_reviews_update on public.month_reviews for update using (public.is_member() and author = auth.uid()) with check (author = auth.uid());
drop policy if exists month_reviews_delete on public.month_reviews;
create policy month_reviews_delete on public.month_reviews for delete using (public.is_member() and author = auth.uid());

-- 실시간 동기화
do $$
declare t text;
begin
  foreach t in array array['goals', 'plan_items', 'month_reviews', 'month_photos'] loop
    if not exists (select 1 from pg_publication_tables where pubname = 'supabase_realtime' and schemaname = 'public' and tablename = t) then
      execute format('alter publication supabase_realtime add table public.%I', t);
    end if;
  end loop;
end $$;
