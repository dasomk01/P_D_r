"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState, type ReactNode } from "react";
import { useStudio } from "./studio-context";
import { Avatar } from "./ui";
import { SignOutButton } from "./sign-out";

interface NavItem {
  href: string;
  label: string;
  short: string;
  en: string;
  /** 현재 경로가 이 메뉴에 속하는지 */
  match: (path: string) => boolean;
}

const startsWith = (...prefixes: string[]) => (path: string) => prefixes.some((p) => path === p || path.startsWith(p + "/"));
const MONTH = /^\/plans\/\d{4}-\d{2}$/;
const REVIEW = /^\/plans\/\d{4}-\d{2}\/review$/;

const NAV_GROUPS: { title: string; items: NavItem[] }[] = [
  {
    title: "우리 계획",
    items: [
      { href: "/", label: "홈", short: "홈", en: "Home", match: (p) => p === "/" },
      { href: "/plans/year", label: "신년 계획", short: "신년", en: "Year", match: startsWith("/plans/year") },
      { href: "/plans/month", label: "이달 계획", short: "이달", en: "Month", match: (p) => p === "/plans/month" || MONTH.test(p) },
      { href: "/plans/review", label: "월말 결산", short: "결산", en: "Review", match: (p) => p === "/plans/review" || REVIEW.test(p) },
      { href: "/plans", label: "지난 기록", short: "기록", en: "Archive", match: (p) => p === "/plans" },
    ],
  },
  {
    title: "인스타 작업실",
    items: [
      { href: "/content", label: "작업실 홈", short: "인스타", en: "Overview", match: startsWith("/content") },
      { href: "/ideas", label: "아이디어 보드", short: "아이디어", en: "Ideas", match: startsWith("/ideas") },
      { href: "/archive", label: "여행 아카이브", short: "아카이브", en: "Travel Archive", match: startsWith("/archive") },
      { href: "/studio", label: "제작실", short: "제작실", en: "Studio", match: startsWith("/studio") },
      { href: "/calendar", label: "콘텐츠 캘린더", short: "캘린더", en: "Calendar", match: startsWith("/calendar") },
      { href: "/library", label: "자료 보관함", short: "자료", en: "Library", match: startsWith("/library") },
      { href: "/characters", label: "그림체 설정집", short: "그림체", en: "Style bible", match: startsWith("/characters") },
    ],
  },
  {
    title: "",
    items: [{ href: "/settings", label: "설정·백업", short: "설정", en: "Settings", match: startsWith("/settings") }],
  },
];

const ALL_NAV = NAV_GROUPS.flatMap((g) => g.items);
const MOBILE_TABS = ["/", "/plans/month", "/plans/review", "/plans/year", "/content"];

export function Shell({ children }: { children: ReactNode }) {
  const path = usePathname();
  const { me, members } = useStudio();
  const [open, setOpen] = useState(false);

  return (
    <div className="min-h-dvh md:grid md:grid-cols-[240px_1fr]">
      {/* Desktop sidebar */}
      <aside className="sticky top-0 hidden h-dvh self-start flex-col border-r hairline bg-ivory px-6 py-8 md:flex">
        <Link href="/" className="mb-10 block">
          <span className="display block text-3xl leading-none text-navy">OUR</span>
          <span className="display block text-3xl italic leading-none text-rose-deep">Studio</span>
        </Link>
        <nav className="flex-1 space-y-6 overflow-y-auto">
          {NAV_GROUPS.map((g, gi) => (
            <div key={gi} className="space-y-0.5">
              {g.title && <p className="eyebrow mb-1.5 px-3 !text-[0.6rem]">{g.title}</p>}
              {g.items.map((n) => (
                <Link
                  key={n.href}
                  href={n.href}
                  className={`group flex items-baseline justify-between rounded-[3px] px-3 py-1.5 text-sm transition ${
                    n.match(path) ? "bg-cream text-navy" : "text-muted hover:text-navy"
                  }`}
                >
                  <span className="whitespace-nowrap">{n.label}</span>
                  <span className="hidden text-[0.6rem] tracking-[0.15em] text-muted/70 group-hover:inline">{n.en.toUpperCase()}</span>
                </Link>
              ))}
            </div>
          ))}
        </nav>
        <div className="space-y-3 border-t hairline pt-5">
          <div className="flex -space-x-1.5">
            {members.map((m) => (
              <Avatar key={m.user_id} member={m} size={26} />
            ))}
          </div>
          <p className="text-xs text-muted">
            <span className="text-navy">{me.display_name}</span> 님으로 로그인
          </p>
          <SignOutButton />
        </div>
      </aside>

      {/* Mobile top bar */}
      <header className="sticky top-0 z-30 flex items-center justify-between border-b hairline bg-ivory/95 px-4 py-3 backdrop-blur md:hidden">
        <Link href="/" className="display text-xl text-navy">
          OUR <em className="text-rose-deep">Studio</em>
        </Link>
        <button onClick={() => setOpen((v) => !v)} className="text-xs tracking-[0.2em] text-navy" aria-expanded={open}>
          {open ? "CLOSE" : "MENU"}
        </button>
      </header>
      {open && (
        <div className="fixed inset-x-0 top-[49px] z-30 max-h-[calc(100dvh-49px)] overflow-y-auto border-b hairline bg-ivory px-4 pb-5 shadow-lg md:hidden">
          {NAV_GROUPS.map((g, gi) => (
            <div key={gi} className="pt-3">
              {g.title && <p className="eyebrow pb-1 !text-[0.6rem]">{g.title}</p>}
              {g.items.map((n) => (
                <Link
                  key={n.href}
                  href={n.href}
                  onClick={() => setOpen(false)}
                  className={`flex justify-between border-b hairline py-2.5 text-sm ${n.match(path) ? "text-navy" : "text-muted"}`}
                >
                  {n.label}
                  <span className="text-[0.62rem] tracking-[0.15em]">{n.en.toUpperCase()}</span>
                </Link>
              ))}
            </div>
          ))}
          <div className="flex items-center justify-between pt-4">
            <span className="text-xs text-muted">{me.display_name}</span>
            <SignOutButton />
          </div>
        </div>
      )}

      <main className="min-w-0 px-4 pb-28 pt-6 md:px-12 md:pb-16 md:pt-12">
        <div className="mx-auto max-w-6xl">{children}</div>
      </main>

      {/* Mobile bottom tabs */}
      <nav className="fixed inset-x-0 bottom-0 z-30 grid grid-cols-5 border-t hairline bg-ivory/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden">
        {MOBILE_TABS.map((href) => {
          const n = ALL_NAV.find((x) => x.href === href)!;
          const on = href === "/content" ? ["/content", "/ideas", "/archive", "/studio", "/calendar", "/library", "/characters"].some((p) => startsWith(p)(path)) : n.match(path);
          return (
            <Link key={href} href={href} className={`py-3 text-center text-[0.68rem] tracking-wide ${on ? "text-navy" : "text-muted"}`}>
              <span className={`mx-auto mb-1 block h-[2px] w-5 ${on ? "bg-rose-deep" : "bg-transparent"}`} />
              {n.short}
            </Link>
          );
        })}
      </nav>
    </div>
  );
}
