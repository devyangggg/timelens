import { describe, expect, it } from "vitest";
import { dateAtISTTime, hourInIST, parseISTDateTime } from "../src/lib/time";
import { getTimeOfDayFactor } from "../src/lib/prediction";

describe("IST clock on a UTC cloud host", () => {
  it("interprets a form deadline as IST and preserves explicit offsets", () => {
    expect(parseISTDateTime("2026-12-01T15:00").toISOString()).toBe("2026-12-01T09:30:00.000Z");
    expect(parseISTDateTime("2026-12-01T15:00:00Z").toISOString()).toBe("2026-12-01T15:00:00.000Z");
  });
  it("uses the IST date across UTC midnight for the 9AM plan", () => {
    expect(dateAtISTTime(new Date("2026-11-30T23:30:00Z"), 9).toISOString()).toBe("2026-12-01T03:30:00.000Z");
  });
  it("uses IST hours for afternoon prediction and day offsets", () => {
    const time = new Date("2026-12-01T08:30:00Z");
    expect(hourInIST(time)).toBe(14);
    expect(getTimeOfDayFactor(time)).toBe(1.15);
    expect(dateAtISTTime(time, 14, 0, -1).toISOString()).toBe("2026-11-30T08:30:00.000Z");
  });
});
