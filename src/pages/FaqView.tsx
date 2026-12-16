import React, { useState } from "react";
import { Link } from "react-router-dom";
import { HelpCircle, ChevronDown, ChevronUp, MessageCircle } from "lucide-react";
import { FAQ_DATA } from "../data/faq";
import { BUSINESS_INFO } from "../data/business";
import FinalCtaSection from "../components/FinalCtaSection";
import PageHeroHeader from "../components/PageHeroHeader";

export default function FaqView() {
  const [openIndex, setOpenIndex] = useState<number | null>(0);

  const toggle = (idx: number) => {
    setOpenIndex(openIndex === idx ? null : idx);
  };

  return (
    <div className="w-full bg-[#0f0f0f] pb-16">
      <PageHeroHeader
        breadcrumbs={[{ label: "Perguntas Frequentes" }]}
        badge="Dúvidas Frequentes"
        title="Perguntas & Respostas Frequentes"
        description="Tudo o que você precisa saber sobre valores, horários, localização, serviços e agendamentos no Gustavinho do Corte no CIC."
      />

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mb-16 space-y-3">
        {FAQ_DATA.map((item, idx) => {
          const isOpen = openIndex === idx;
          return (
            <div
              key={idx}
              className="bg-[#18181b] border border-[#27272a] rounded-xl overflow-hidden transition-colors hover:border-[#d4af37]/50"
            >
              <button
                type="button"
                id={`faq-question-${idx}`}
                aria-expanded={isOpen}
                aria-controls={`faq-answer-${idx}`}
                onClick={() => toggle(idx)}
                className="w-full p-5 text-left font-semibold text-white text-base flex items-center justify-between gap-4 focus-visible:outline focus-visible:outline-2 focus-visible:outline-[#d4af37] min-h-[56px]"
              >
                <span>{item.question}</span>
                {isOpen ? (
                  <ChevronUp className="w-5 h-5 text-[#d4af37] shrink-0" />
                ) : (
                  <ChevronDown className="w-5 h-5 text-[#a1a1aa] shrink-0" />
                )}
              </button>

              <div id={`faq-answer-${idx}`} role="region" aria-labelledby={`faq-question-${idx}`} hidden={!isOpen} className="px-5 pb-5 pt-0 text-[17px] text-[#a1a1aa] leading-relaxed border-t border-[#27272a]/60 pt-3 font-normal">
                  {item.answer}
                  {item.showPriceLink && (
                    <Link to="/precos" className="mt-2 inline-flex min-h-[44px] items-center font-semibold text-[#e4c865] underline underline-offset-4 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#e4c865]">
                      Ver tabela de preços
                    </Link>
                  )}
                </div>
            </div>
          );
        })}
      </div>

      <FinalCtaSection />
    </div>
  );
}
