import { redirect } from "next/navigation";
import { kstToday } from "@/lib/dates";

export const dynamic = "force-dynamic";

export default function ThisYear() {
  redirect(`/plans/year/${kstToday().slice(0, 4)}`);
}
