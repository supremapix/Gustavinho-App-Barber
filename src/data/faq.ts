export interface FAQItem {
  question: string;
  answer: string;
  category?: string;
  showPriceLink?: boolean;
}

export const FAQ_DATA: FAQItem[] = [
  {
    question: "Quem é Gustavinho do Corte e onde fica a barbearia?",
    answer: "Gustavinho do Corte é uma barbearia profissional de referência no bairro CIC em Curitiba - PR, localizada na Rua Desembargador Cid Campelo, 5212. Oferece cortes masculinos, barboterapia, platinado e planos de assinatura."
  },
  {
    question: "Qual é o valor do corte de cabelo e da barba?",
    answer: "A tabela de preços do site reúne os valores do corte masculino, da barba completa e do combo cabelo + barba.",
    showPriceLink: true
  },
  {
    question: "Qual o horário de funcionamento da barbearia? Atende sábado?",
    answer: "Sim! A barbearia funciona de segunda a sábado, das 09:00 às 19:00. Não abre aos domingos."
  },
  {
    question: "Como faço para agendar um horário?",
    answer: "Use a opção Agendar para escolher o serviço, a data e o horário no sistema online. Preencha seus dados, revise as informações e conclua a confirmação. O agendamento só está concluído quando o sistema mostrar a confirmação. Se preferir atendimento pelo WhatsApp, use o botão específico ou fale com (41) 99838-4885."
  },
  {
    question: "Quais serviços a barbearia oferece?",
    answer: "A barbearia oferece corte masculino, barboterapia, combo cabelo + barba, sobrancelha, acabamento, luzes, platinado, pigmentação e selagem. Para consultar valores, veja a tabela de preços.",
    showPriceLink: true
  },
  {
    question: "Como funcionam os planos mensais de assinatura?",
    answer: "Com os planos mensais você paga um valor fixo por mês (Plano Cabelo R$ 90/mês, Plano Barba R$ 80/mês ou Plano VIP Total R$ 140/mês) e tem direito a cortes e/or barbas ilimitados durante todo o mês, além de atendimento prioritário."
  },
  {
    question: "Como chegar na barbearia no CIC?",
    answer: "Estamos situados na Rua Desembargador Cid Campelo, 5212 no CIC. É fácil chegar de carro via Linha Verde, Juscelino Kubitschek ou João Bettega, além de fácil acesso por ônibus vindos dos terminais do CIC, Capão Raso e Pinheirinho."
  },
  {
    question: "Aceita cartão de crédito, débito e PIX?",
    answer: "Sim, aceitamos PIX, cartões de débito, cartões de crédito e dinheiro."
  }
];
