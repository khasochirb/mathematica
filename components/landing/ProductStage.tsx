import Image from "next/image";
import type { CSSProperties, ReactNode } from "react";

// The landing page's pictures: real screens of the site on a blue ground.
// The files in public/landing are captures of the live pages and of a real
// PDF, one set per language. Re-capture them when those screens change.

type Lang = "en" | "mn";

const SIZES = {
  test: [1600, 1024],
  bank: [560, 1149],
  results: [1100, 1133],
  "sheet-a": [760, 1075],
  "sheet-b": [760, 1075],
} as const;

function Shot({ name, lang, alt = "", priority }: {
  name: keyof typeof SIZES;
  lang: Lang;
  alt?: string;
  priority?: boolean;
}) {
  const [width, height] = SIZES[name];
  return (
    <Image
      src={`/landing/${name}-${lang}.webp`}
      width={width}
      height={height}
      alt={alt}
      priority={priority}
      unoptimized
      className="block w-full h-auto"
    />
  );
}

export const BLUE_GROUND: CSSProperties = {
  background:
    "radial-gradient(circle at 18% 0%, #5bb6ff, transparent 52%), linear-gradient(155deg, #0d8bea 0%, #0664bd 55%, #07489a 100%)",
};

const PAPER: CSSProperties = {
  boxShadow: "0 1px 3px rgba(10,30,70,.10), 0 30px 60px -20px rgba(8,32,80,.32)",
};
const WINDOW: CSSProperties = {
  boxShadow: "0 2px 6px rgba(10,30,70,.06), 0 40px 80px -24px rgba(8,32,80,.38)",
};

function Phone({ className, children }: { className: string; children: ReactNode }) {
  return (
    <div
      className={`absolute bg-[#10161f] p-[7px] rounded-[34px] ${className}`}
      style={{ boxShadow: "0 40px 80px -20px rgba(8,32,80,.5)" }}
    >
      <div className="rounded-[27px] overflow-hidden">{children}</div>
    </div>
  );
}

/** The wide picture under the headline: a test, the problem bank on a phone,
 *  and two printed sheets. On a small screen the phone leads. */
export function HeroStage({ lang }: { lang: Lang }) {
  const alt =
    lang === "mn"
      ? "Сайтын жинхэнэ дэлгэц: тест, бодлогын сан, хэвлэх дасгал"
      : "Real screens from the site: a test, the problem bank and printable sheets";
  return (
    <div
      className="relative overflow-hidden mx-auto w-full max-w-[1360px] h-[440px] sm:h-auto sm:aspect-[1360/560] rounded-t-[24px] lg:rounded-t-[32px]"
      style={BLUE_GROUND}
    >
      <div
        className="absolute overflow-hidden rounded-[8px] w-[62%] left-[-16%] top-[88px] sm:w-[27%] sm:left-[4.5%] sm:top-[17%] -rotate-[7deg]"
        style={PAPER}
      >
        <Shot name="sheet-a" lang={lang} />
      </div>
      <div
        className="absolute overflow-hidden rounded-[8px] w-[62%] right-[-16%] top-[76px] sm:w-[27%] sm:right-[4.5%] sm:top-[15%] rotate-[7deg]"
        style={PAPER}
      >
        <Shot name="sheet-b" lang={lang} />
      </div>
      <div
        className="absolute overflow-hidden hidden sm:block rounded-[16px] w-[59%] left-[20.5%] top-[10.5%]"
        style={WINDOW}
      >
        <Shot name="test" lang={lang} alt={alt} priority />
      </div>
      <Phone className="w-[230px] left-1/2 -ml-[115px] top-[44px] sm:ml-0 sm:left-auto sm:w-[16.5%] sm:min-w-[120px] sm:right-[8%] sm:top-[32%]">
        <Shot name="bank" lang={lang} priority />
      </Phone>
    </div>
  );
}

/** The results screen of a finished test. */
export function ResultsStage({ lang }: { lang: Lang }) {
  return (
    <div className="relative overflow-hidden w-full aspect-[100/85]" style={BLUE_GROUND}>
      <div
        className="absolute overflow-hidden rounded-t-[16px] left-[8%] right-[8%] top-[10%]"
        style={WINDOW}
      >
        <Shot
          name="results"
          lang={lang}
          alt={
            lang === "mn"
              ? "Тестийн үр дүнгийн дэлгэц: оноо, зөв буруу хариулт, сэдэв бүрийн үр дүн"
              : "A test's results: the score, right and wrong answers, and the result for each topic"
          }
        />
      </div>
    </div>
  );
}
