# Padrão obrigatório de vídeos curtos (Shorts / Reels / TikTok)

Vale para **todos os projetos novos**, com qualquer ferramenta de animação. Se outro guia disser algo diferente, **este arquivo ganha**. Vídeos já finalizados não precisam ser refeitos.

## 1. Duração e ritmo (anti-barriga)

- **Humor/brainrot: 30 a 42 segundos por padrão.** Só passe disso se o criador pedir ou se cada trecho extra trouxer uma piada nova. Os outros formatos seguem a duração pedida.
- **Premissa simples não vira vídeo de 1 minuto.** Se uma frase pode sair sem ninguém sentir falta, ela sai.
- **Pausa entre falas: até 0,25 s.** Pausa maior (até 0,6 s) só quando ela é a piada, e com algo acontecendo na tela.
- **Micro-gancho ou virada a cada 3 a 5 s**: piada, susto, revelação, objeto novo ou mudança de situação. Marque o segundo de cada um no plano de animação.

Orçamento para humor de ~36 s: gancho até 3 s · absurdo montado até 9 s · escalada com 3 ou 4 piadas até 27 s · revelação até 32 s · punchline e corte.

## 2. Pagamento visual das piadas

- **Falou, apareceu.** Todo lugar, animal, objeto, ligação, mudança de clima ou de luz citado precisa aparecer no corte em que é citado (cenário, prop, filtro ou enquadramento). Narração sobre fundo parado está errada.
- No plano de animação, a coluna **Payoff visual** é obrigatória: uma linha por referência. Linha vazia = refazer a cena ou cortar a fala.
- **No máximo 2 cortes seguidos com o mesmo enquadramento**, e no máximo ~8 s seguidos no mesmo cenário sem uma quebra (close de reação, outro canto, imaginação do personagem, luz diferente).
- Alterne plano aberto, close de reação, corte seco e zoom curto (0,3 a 0,8 s).

## 3. Atores sempre vivos

- **Ninguém congela.** Quem não está falando também pisca, respira, inclina a cabeça, acompanha com os olhos e reage (choque, deboche, segurar o riso).
- **Piscadas fora de sincronia** entre os personagens.
- **Pico de expressão junto com o pico da voz**: olhos, sobrancelhas, corpo e zoom sobem na palavra mais forte da frase.
- **Ninguém atravessa ninguém**, nem os móveis. Em 3D, teste por medição, não só no olho.

## 4. Fechamento

- **Acabe no pico da punchline** ou em um loop limpo. Depois da última palavra, **no máximo 0,35 s**: o tempo de uma reação curta.
- Sem tela parada, sem música sobrando, sem silêncio e sem cauda de reverb.
- No humor, a pergunta para comentar vai no **comentário fixado**; só entra no vídeo se for a própria piada.

## 5. QA obrigatório antes de entregar

Rode no vídeo final:

```bash
node tools/qa.mjs <video.mp4> --humor --roteiro <falas.txt> --transcricao <transcricao.txt>
```

A transcrição vem de um reconhecimento de voz (Whisper) feito **na faixa de voz final**, não do roteiro. Só entregue com **zero erro**. O que a ferramenta não mede, confira nos quadros:

- [ ] Duração dentro do alvo e sem pausa morta.
- [ ] Nenhuma palavra inventada, cortada, com sotaque errado ou em **idioma fora do roteiro**. Palavra estranha: gere de novo ou troque a frase.
- [ ] Sem chiado, estalo, corte seco na voz ou volume pulando.
- [ ] Cada referência do roteiro tem seu payoff visual.
- [ ] Micro-gancho a cada 3 a 5 s e enquadramentos variados.
- [ ] Ninguém congelado e ninguém atravessando ninguém.
- [ ] **Margens seguras (1080×1920):** legenda, texto, rosto e objeto importante ficam longe de ~10% do topo, ~20% da base, ~12% da direita e ~5% da esquerda, onde o app põe botões e descrição.
- [ ] Acaba na punchline.

**Diga a verdade na entrega:** a IA não ouve o áudio. Informe o que foi medido e peça para o criador ouvir uma vez antes de postar.
