"use client";

import { Facebook, MapPin, Phone } from "lucide-react";
import { useLang } from "@/lib/lang-context";
import { ADDRESS, FACEBOOK_MESSAGE_URL, MAP_URL, PHONES, tel } from "@/lib/contact-info";

const TEXT = {
  title: { en: "Need extra help?", mn: "Нэмэлт тусламж хэрэгтэй юу?" },
  body: {
    en: "You know where to find us. Visit, call or send us a message.",
    mn: "Манайд хүрэлцэн ирж, утсаар ярьж эсвэл Facebook-ээр бичиж болно.",
  },
  visit: { en: "Visit us", mn: "Хаяг" },
  call: { en: "Call us", mn: "Утас" },
  write: { en: "Message us", mn: "Зурвас бичих" },
  facebook: { en: "Message us on Facebook", mn: "Facebook-ээр бичих" },
};

/** Where to find the academy: address, phones and Facebook. */
export default function ExtraHelp({ className = "" }: { className?: string }) {
  const l = useLang().lang === "mn" ? "mn" : "en";
  const link = { color: "var(--accent)" };
  return (
    <section
      id="extra-help"
      className={`rounded-[14px] p-6 lg:p-8 text-left ${className}`}
      style={{ background: "var(--bg-1)", border: "1px solid var(--line)" }}
    >
      <h2 className="title text-[22px]" style={{ color: "var(--fg)" }}>{TEXT.title[l]}</h2>
      <p className="mt-1.5 text-[15px]" style={{ color: "var(--fg-1)" }}>{TEXT.body[l]}</p>
      <div className="mt-6 grid gap-6 md:grid-cols-[1.5fr_1fr_auto]">
        <div>
          <div className="eyebrow mb-2">{TEXT.visit[l]}</div>
          <a href={MAP_URL} target="_blank" rel="noopener noreferrer" className="flex gap-2 text-[14px] leading-relaxed" style={link}>
            <MapPin className="h-4 w-4 mt-1 shrink-0" />
            <span>{ADDRESS[l]}</span>
          </a>
        </div>
        <div>
          <div className="eyebrow mb-2">{TEXT.call[l]}</div>
          <div className="flex flex-col gap-2">
            {PHONES.map((p) => (
              <a key={p} href={tel(p)} className="flex items-center gap-2 tabular text-[15px]" style={link}>
                <Phone className="h-4 w-4" /> {p}
              </a>
            ))}
          </div>
        </div>
        <div>
          <div className="eyebrow mb-2">{TEXT.write[l]}</div>
          <a href={FACEBOOK_MESSAGE_URL} target="_blank" rel="noopener noreferrer" className="btn btn-primary whitespace-nowrap text-[13px]">
            <Facebook className="h-4 w-4" /> {TEXT.facebook[l]}
          </a>
        </div>
      </div>
    </section>
  );
}
