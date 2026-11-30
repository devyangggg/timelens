/** Campus demo clock: use IST independently of the server or browser timezone. */
export const APP_TIME_ZONE = "Asia/Kolkata";

export function hourInIST(date: Date): number {
  return Number(new Intl.DateTimeFormat("en-GB", {
    timeZone: APP_TIME_ZONE, hour: "numeric", hourCycle: "h23",
  }).format(date));
}

export function dateAtISTTime(date: Date, hour: number, minute = 0, dayOffset = 0): Date {
  const shifted = new Date(date.getTime() + dayOffset * 86_400_000);
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: APP_TIME_ZONE, year: "numeric", month: "2-digit", day: "2-digit",
  }).formatToParts(shifted);
  const part = (type: string) => parts.find((entry) => entry.type === type)!.value;
  return new Date(`${part("year")}-${part("month")}-${part("day")}T${String(hour).padStart(2, "0")}:${String(minute).padStart(2, "0")}:00+05:30`);
}

export function parseISTDateTime(value: string): Date {
  const localInput = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?$/;
  return new Date(localInput.test(value) ? `${value}+05:30` : value);
}
