import { redirect } from "next/navigation";
import { kstToday } from "@/lib/dates";

export const dynamic = "force-dynamic";

export default function ThisMonthReview() {
  redirect(`/plans/${kstToday().slice(0, 7)}/review`);
}
