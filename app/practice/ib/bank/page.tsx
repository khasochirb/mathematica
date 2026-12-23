import BankTiles from "@/components/bank/BankTiles";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import { HubShell, HubHeader, HubSection } from "@/components/hub/HubKit";
import { getIbBankTopic } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import { bankSize } from "@/lib/problem-bank";
import { catalogSubject } from "@/lib/worksheet";

export const metadata = { title: "IB Math · Problem bank" };

// The IB hub's problem bank: the SL collection and the HL extension, split
// exactly like the live courses.
export default function IbBankPage() {
  const sl = practiceTopic(getIbBankTopic("sl"));
  const hl = practiceTopic(getIbBankTopic("hl"));
  return (
    <HubShell>
      <HubHeader
        back="/practice/ib"
        eyebrow={{ en: "IB Math", mn: "IB Math" }}
        title={{ en: "Problem bank", mn: "Бодлогын сан" }}
        aside={
          <WorksheetBuilder
            subjects={[catalogSubject(sl, null), catalogSubject(hl, null)]}
            className="btn btn-primary shrink-0 text-[13px]"
          />
        }
      />
      <div className="-mt-3">
        <HubSection
          title={{ en: "Choose a level", mn: "Түвшнээ сонгоно уу" }}
          note={{
            en: "HL students work through both: the HL collection holds only what HL adds to SL.",
            mn: "HL-ийн сурагч хоёуланг нь ажиллана: HL цуглуулгад SL дээр нэмэгддэг сэдвүүд л орсон.",
          }}
        >
          <BankTiles
            slugs={["ib-sl", "ib-hl"]}
            sizes={{ "ib-sl": bankSize(sl), "ib-hl": bankSize(hl) }}
            hrefs={{ "ib-sl": "/practice/ib/bank/sl", "ib-hl": "/practice/ib/bank/hl" }}
          />
        </HubSection>
      </div>
    </HubShell>
  );
}
