import MathText from "@/components/esh/MathText";

// The Digital SAT's formula reference sheet, drawn for print: the same
// formulas and the same three facts a student gets on test day, as plain
// black line art (inline SVG, so it needs no image request and prints sharp).

const S = { fill: "none", stroke: "#111", strokeWidth: 1.4 } as const;
const D = { ...S, strokeDasharray: "4 3", strokeWidth: 1 } as const;
const L = { fontFamily: "var(--font-book), serif", fontStyle: "italic", fontSize: 13, fill: "#111" } as const;

function Cell({ children, formula, caption }: { children: React.ReactNode; formula: string; caption?: string }) {
  return (
    <figure className="ref-cell">
      <svg viewBox="0 0 140 100" width="100%" role="img">
        {children}
      </svg>
      <figcaption>
        {caption ? <div className="ref-cap">{caption}</div> : <MathText text={formula} />}
      </figcaption>
    </figure>
  );
}

export default function SatReferenceSheet() {
  return (
    <section className="ref">
      <h2 className="pp-key-h ref-h">Reference Sheet</h2>
      <div className="ref-grid">
        <Cell formula="$A = \pi r^2 \quad C = 2\pi r$">
          <circle cx="70" cy="50" r="38" {...S} />
          <circle cx="70" cy="50" r="2" fill="#111" />
          <line x1="70" y1="50" x2="108" y2="50" {...S} />
          <text x="86" y="44" {...L}>r</text>
        </Cell>
        <Cell formula="$A = \ell w$">
          <rect x="25" y="25" width="85" height="50" {...S} />
          <text x="66" y="92" {...L}>ℓ</text>
          <text x="117" y="54" {...L}>w</text>
        </Cell>
        <Cell formula="$A = \tfrac{1}{2}bh$">
          <polygon points="15,85 125,85 80,12" {...S} />
          <line x1="80" y1="12" x2="80" y2="85" {...D} />
          <rect x="80" y="77" width="8" height="8" {...S} strokeWidth={1} />
          <text x="68" y="55" {...L}>h</text>
          <text x="66" y="99" {...L}>b</text>
        </Cell>
        <Cell formula="$c^2 = a^2 + b^2$">
          <polygon points="30,12 30,85 125,85" {...S} />
          <rect x="30" y="77" width="8" height="8" {...S} strokeWidth={1} />
          <text x="18" y="52" {...L}>a</text>
          <text x="75" y="99" {...L}>b</text>
          <text x="82" y="42" {...L}>c</text>
        </Cell>
        <Cell formula="" caption="Special right triangle">
          <polygon points="30,20 30,85 125,85" {...S} />
          <rect x="30" y="77" width="8" height="8" {...S} strokeWidth={1} />
          <text x="15" y="56" {...L}>x</text>
          <text x="80" y="47" {...L}>2x</text>
          <text x="66" y="99" {...L}>x√3</text>
          <text x="34" y="36" {...L} fontStyle="normal" fontSize={11}>60°</text>
          <text x="96" y="80" {...L} fontStyle="normal" fontSize={11}>30°</text>
        </Cell>
        <Cell formula="" caption="Special right triangle">
          <polygon points="40,15 40,85 110,85" {...S} />
          <rect x="40" y="77" width="8" height="8" {...S} strokeWidth={1} />
          <text x="26" y="54" {...L}>s</text>
          <text x="72" y="99" {...L}>s</text>
          <text x="80" y="44" {...L}>s√2</text>
          <text x="44" y="32" {...L} fontStyle="normal" fontSize={11}>45°</text>
          <text x="84" y="80" {...L} fontStyle="normal" fontSize={11}>45°</text>
        </Cell>
        <Cell formula="$V = \ell wh$">
          <rect x="20" y="35" width="75" height="45" {...S} />
          <polyline points="20,35 45,15 120,15 120,60 95,80" {...S} />
          <line x1="95" y1="35" x2="120" y2="15" {...S} />
          <polyline points="20,80 45,60 120,60" {...D} />
          <line x1="45" y1="15" x2="45" y2="60" {...D} />
          <text x="54" y="94" {...L}>ℓ</text>
          <text x="112" y="78" {...L}>w</text>
          <text x="8" y="62" {...L}>h</text>
        </Cell>
        <Cell formula="$V = \pi r^2 h$">
          <ellipse cx="70" cy="20" rx="35" ry="9" {...S} />
          <path d="M35 80 A35 9 0 0 0 105 80" {...S} />
          <path d="M35 80 A35 9 0 0 1 105 80" {...D} />
          <line x1="35" y1="20" x2="35" y2="80" {...S} />
          <line x1="105" y1="20" x2="105" y2="80" {...S} />
          <line x1="70" y1="20" x2="105" y2="20" {...S} />
          <circle cx="70" cy="20" r="1.8" fill="#111" />
          <text x="84" y="14" {...L}>r</text>
          <text x="112" y="54" {...L}>h</text>
        </Cell>
        <Cell formula="$V = \tfrac{4}{3}\pi r^3$">
          <circle cx="70" cy="50" r="38" {...S} />
          <path d="M32 50 A38 10 0 0 0 108 50" {...S} />
          <path d="M32 50 A38 10 0 0 1 108 50" {...D} />
          <line x1="70" y1="50" x2="108" y2="50" {...S} />
          <circle cx="70" cy="50" r="1.8" fill="#111" />
          <text x="86" y="66" {...L}>r</text>
        </Cell>
        <Cell formula="$V = \tfrac{1}{3}\pi r^2 h$">
          <path d="M35 80 A35 9 0 0 0 105 80" {...S} />
          <path d="M35 80 A35 9 0 0 1 105 80" {...D} />
          <line x1="35" y1="80" x2="70" y2="10" {...S} />
          <line x1="105" y1="80" x2="70" y2="10" {...S} />
          <line x1="70" y1="10" x2="70" y2="80" {...D} />
          <line x1="70" y1="80" x2="105" y2="80" {...S} />
          <text x="58" y="52" {...L}>h</text>
          <text x="86" y="96" {...L}>r</text>
        </Cell>
        <Cell formula="$V = \tfrac{1}{3}\ell wh$">
          <polyline points="15,85 95,85 125,62" {...S} />
          <polyline points="15,85 45,62 125,62" {...D} />
          <line x1="70" y1="8" x2="15" y2="85" {...S} />
          <line x1="70" y1="8" x2="95" y2="85" {...S} />
          <line x1="70" y1="8" x2="125" y2="62" {...S} />
          <line x1="70" y1="8" x2="45" y2="62" {...D} />
          <line x1="70" y1="8" x2="70" y2="73.5" {...D} />
          <text x="58" y="48" {...L}>h</text>
          <text x="52" y="98" {...L}>ℓ</text>
          <text x="114" y="80" {...L}>w</text>
        </Cell>
      </div>
      <div className="ref-facts">
        <p>The number of degrees of arc in a circle is 360.</p>
        <p>
          The number of radians of arc in a circle is <MathText text="$2\pi$" />.
        </p>
        <p>The sum of the measures in degrees of the angles of a triangle is 180.</p>
      </div>
    </section>
  );
}
