---
title: "AI as a codebreaker"
subtitle: "From a chatbot that guesses to an agent with tools, and why the right words matter"
---

# AI as a codebreaker

**By the end you'll know why the same cipher can get a perfect answer from one AI and nonsense from another, and how to tell which one you've got.**

## Just paste it in?

Here's a ciphertext:

`AOL VDS PU AOL VSK IHYU JVBUAZ AOL ZAHYZ LCLYF UPNOA.`

You could break it with Guide 2. (Try it if you like. The answer's at the end of the chapter.) Or you could open an AI chatbot, paste it in, and type "Decrypt this." Go on, admit it. You've thought about it.

We did exactly that, in December 2026, with eleven small ciphers of our own and a dozen different AI setups. Sometimes the answer came back in a second, perfect. Sometimes it came back in a second, perfectly wrong.

One model, asked to undo a rail fence, announced with total calm that the message was `THE CAKE IS A LIE BUT THE BAKERY IS CLOSED`. The real message was about packing a blue kite.

So does AI break ciphers? Yes. And no. It depends on which AI you ask, what you say to it, and what tools you let it use. We'll take them one at a time.

## What a chatbot is

A chatbot is a **language model** with a chat window on top. The model learned from a gigantic pile of text (websites, books, computer code), and what it learned is one trick, done extremely well, which is guessing what comes next. Give it the start of a sentence and it predicts a likely next piece, then the next, then the next. That's how it writes whole paragraphs.

That one trick explains most of what happens when you hand it a cipher.

**It remembers what it's seen often.** ROT13 (a Caesar shift of 13) is all over the internet, because people use it to hide spoilers. A Caesar shift of 2 isn't. In a 2024 study, GPT-4 decoded ROT13 about half the time and a shift of 2 almost never (51% against 2%). For you, those two jobs are equally easy. For the model, one is an old friend and the other is a stranger.

**It doesn't see letters.** A language model reads text in chunks called **tokens**, which are often whole words or pieces of words. It might see "codebreaker" as two or three chunks, not eleven letters. Ask it to count the E's in a sentence and it's working half blind. And counting letters is most of what this book asks you to do.

**It pulls everything toward ordinary English.** The model's whole life is guessing likely words, so when it decodes, it drifts toward a likely sentence, even when the real message is odd. In one test, GPT-4 decoded about half of ordinary sentences but only 13% of strange ones. In another study, hiding random letters instead of a sentence made decoding drop by about four fifths. Hand it a message nobody would ever say, and it may quietly "fix" it into one that somebody would.

## A ladder of help

You don't have to use a chatbot bare. Here's a ladder of four rungs, from least help to most.

1. **The bare chatbot.** "Decrypt this." Nothing else.
2. **The chatbot with the right words.** You name the families it might be and the methods to try. "It could be a Caesar shift, a Vigenère or a transposition. Count the letters. Try all 26 shifts. Find the key length with the index of coincidence."
3. **The model with tools.** It may write a small program and run it, so a computer does the counting and shifting, exactly.
4. **An agent with tools and skills.** An **agent** is a model that can act on its own. It runs code, looks at the result, and tries again. You give it a toolbox (for example this book's Python package, `cribs`) and a **skill**, which is a set of instructions written by someone who knows the job.

How high does the ladder go? Professionals live on the top rung. In a 2026 study (a preprint, so other scientists haven't checked it yet), agents running the newest models read the computer code of real modern ciphers. They'd been designed by experts, and each one had a known weakness. The agents broke between 65% and 86% of them, and some of their attacks had never been published. That's far harder than anything in this book.

## Our experiment

We wanted numbers for the ciphers in this book, with today's models, so we made some. We wrote eleven short messages of our own and encrypted each a different way. Caesar, ROT13, Atbash, a reversed message, a Caesar in blocks of five, a rail fence, a Vigenère, a substitution, a columnar transposition, and a Vigenère and a substitution in blocks of five. (Blocks of five means no spaces between words, which makes a cipher much harder.)

Then we asked eight AI models to break them, on each rung of the ladder. They came from three companies: Anthropic (Claude), Google (Gemini and Gemma) and OpenAI (GPT). Some are big and new. Some are small, or older. Here's how many of the eleven ciphers each one broke. The darker the square, the more it broke.

![A grid with eight rows, one per AI model, and four columns, one per rung: bare, with the right words, with tools, and with tools and cribs. Each square shows how many of the eleven ciphers that model broke on that rung, and the darker its blue, the more it broke. The rows get darker toward the right, and the bigger models (Claude Sonnet and Opus) are dark all the way across.](figures/ai-models-by-setup.png)

(The tool runs were allowed to think a bit harder than "a little", so the first two columns are the fairest way to compare models.)

Start with the first column, and you'll see that the bigger, newer models do far better bare. Sonnet and Opus broke ten of the eleven with nothing but "Decrypt this", and all eleven when we let them think harder. The small models broke the famous ciphers and stumbled on the rest. The oldest model, GPT-4o mini from 2024, broke just one.

Now read along the rows. Almost every step to the right helps. Claude Haiku 5.5 broke seven bare, eight with the right words, ten with tools, and all eleven with the toolbox. GPT-5.4 mini went from five to all eleven. Claude Haiku 4.5, a model from October 2025, went from seven to ten. With the toolbox it broke all four it couldn't break bare (the plain Vigenère, the columnar, and the Vigenère and substitution in blocks). Oddly, it then lost the substitution with spaces, which it had broken bare every time. More help usually helps. Not always.

### Which ciphers are hard?

The same results can be added up the other way. Instead of asking how many ciphers each model broke, ask how many models broke each cipher. Eight models took part, so 8 is a cipher that every model broke.

![A grid with eleven rows, one per cipher, from Caesar down to substitution in blocks, and the same four columns. Each square shows how many of the eight models broke that cipher on that rung. The top four rows (Caesar, ROT13, Atbash and reversed) are dark everywhere. The lower rows are pale on the left and turn dark on the right, except substitution in blocks, which stays pale until the last column.](figures/ai-ciphers-by-setup.png)

The top four rows are dark everywhere. Caesar, ROT13, Atbash and a reversed message are so famous that nearly every model broke them bare. Further down, the squares on the left go pale. Bare, only one model in eight broke the columnar transposition, and only one broke the Vigenère in blocks. Taking away the spaces between words is what makes a cipher hard for an AI, just as it is for you. Then look right. With tools, most models broke most of them. The substitution in blocks held out longest. With plain Python, only two models broke it. With the `cribs` toolbox, most of them did.

### Model by cipher

There's a third way to add them up, too. For each model and each cipher, count the rungs (out of four) where the model broke it.

![A grid with eight rows, one per model, and eleven columns, one per cipher. Each square shows on how many of the four rungs that model broke that cipher. Claude Sonnet and Opus are dark almost everywhere. GPT-4o mini is dark only on the first four ciphers and pale with zeros on all the rest.](figures/ai-models-by-cipher.png)

A row that's dark all the way across is a model that hardly needed help, like Sonnet and Opus. A pale square is a cipher that beat that model on most rungs. Look at GPT-4o mini. Apart from the reversed message and ROT13, its row is pale, and after the four famous ciphers it's nothing but zeros. It didn't break a single one of the hard seven, on any rung, even with tools.

A warning about luck. We tried each cipher three times on each rung (a few of Google's, fewer), and counted it as broken when most of the tries broke it. Where a square shows two numbers, like 7/8, some tries couldn't run, so it shows how many broke out of how many we tried. That's enough to trust the big differences, not the small ones, and these models change every few months anyway. Every prompt, every answer and the program that ran them are on the book's GitHub page, in [experiments/llm-cryptanalysis](https://github.com/thorwhalen/cryptology/tree/main/experiments/llm-cryptanalysis). You can check our work, or run it again with whatever model exists when you read this.

## Words are a key

Here's the hint we gave on the second rung, cut short:

> It is a classical cipher. Families to consider: Caesar shift, Atbash, reversed text, monoalphabetic substitution, Vigenère, and transposition. Methods: frequency analysis; try all 26 shifts; the index of coincidence; for Vigenère, find the key length, then do frequency analysis column by column; for transposition, try rail counts and column widths.

There's nothing secret in it. Every word comes from this book. But look what it did. Claude Sonnet, thinking a little, had been stuck on the columnar transposition, three tries out of three. With the hint, it broke it, three tries out of three. Claude Opus, stuck on the Vigenère in blocks, broke that too, every time. And the small Gemma 4 went from nothing at all on the substitution to the whole message.

Other researchers found the same thing. In a big test called CipherBank, telling a model which cipher it faced and which steps to follow more than doubled one model's score, from about 26 out of 100 to about 58. The words that helped were words that describe a **method**. Telling a model "you are an expert codebreaker" didn't help, on average. Telling it to work it out step by step did, a lot, on letter puzzles.

Did the words help every model? Not much, for some. Gemini Flash-Lite broke two more ciphers with them, far fewer than it broke with tools. GPT-5.4 mini, thinking only a little, did no better with them than without. Words point a model at the right method, but they can't give it the ability to do it.

That's one reason this book bothers with names like "index of coincidence" and "crib". A name is a handle. With the right handles, you can steer an AI toward the right method. You can also understand what it tells you back, which matters just as much.

## Tools: let the computer count

A language model is bad at counting letters. A computer program is perfect at it. So why not let the model write a program and run it? That's the third rung, and it works. In one study, letting a model run code took it from 38% to 97% on a counting task (with an older model, in 2023).

In our experiment, Gemini Flash-Lite went from two ciphers to eight once it could run code. Claude Haiku 4.5 went from seven to eight with plain Python, and to ten with `cribs`, this book's toolbox. Why the difference?

With plain Python it had to invent its tools as it went, and sometimes it invented badly. On the columnar transposition it wrote its own solver and came back, very sure of itself, with `THE WITCHES ARE ABOUT TO TURN THE LIONS LOOSE`. The real message was about meeting by the third lamp post. With a toolbox made by someone who knows the job, it didn't need to invent anything.

Tools only help a model that knows how to use them. GPT-4o mini, the oldest model we tried, broke two ciphers with Python, one more than it broke bare. Its trouble showed best on the easiest cipher of all, the reversed message. It wrote a correct little program to turn the text around, but it forgot to print the answer, so it saw nothing. It ran the same program again. And again. Forty times, until we stopped it. It never noticed what was wrong.

## Skills: instructions from someone who knows

The top rung adds a **skill**, written instructions that tell an agent how to do a job well. The `cribs` package comes with one, called [codebreaker](https://github.com/thorwhalen/cribs/tree/main/skills/codebreaker). It tells an agent to do what this book teaches. Measure the ciphertext, name the family from the measurements, attack that family, and check that the answer reads as English.

Did the skill help on our eleven ciphers? Not in any way we could measure. The models with the toolbox were already breaking everything. Skills matter more on harder problems. A 2026 study of agents doing many kinds of work found that skills written by people who knew the subject helped, and skills the AI wrote for itself made things worse. So even at the top of the ladder, someone has to know the method.

## Confidently wrong

What do the lying cake and the loose lions have in common? Neither model said "I'm not sure". Each one gave a smooth, grammatical, completely invented answer. People call this a **hallucination**. It's the most dangerous thing an AI does with a cipher, because a wrong answer that reads well looks exactly like a right one.

You can catch it, though, because you know how ciphers work.

- **Does it fit?** A transposition only moves letters around, so the answer must use exactly the letters of the ciphertext. Count them.
- **Does it go back?** Encrypt the answer with the key the AI gave. Do you get the ciphertext?
- **Does it make sense?** Strange messages do exist, but an answer that sounds like a famous joke deserves suspicion.

Try the first check on the witches. The columnar ciphertext had 40 letters, with a single O. The witches' answer has 37 letters and five O's. You'd have caught it in a minute, without a computer.

That checking is the judging that *Brain, pencil or computer?* says to keep for yourself. The AI can do the chores. Deciding whether to believe it is your job.

## Using AI to learn

If all you want is the answer, the top rung gets it. An agent with a good toolbox breaks every cipher in this book. But if you want to learn codebreaking, an answer machine teaches you nothing. The research in *Brain, pencil or computer?* says it can even leave you worse off than if you'd never used it.

So use AI the way you'd use a good teacher. Ask it what to measure first, not what the message says. Ask it to explain the step you're stuck on. Ask it to check *your* answer. And when a competition's own rules say no AI, that settles it. Follow them.

(The message at the top of the chapter, by the way, is a shift of 7. It says the owl in the old barn counts the stars every night. You didn't need a chatbot for that one.)

## Words to know

- **Language model**: a program that learned from a huge amount of text to predict the next piece of text.
- **Chatbot**: a language model with a chat window on top.
- **Token**: one of the chunks (a word or a piece of a word) a language model reads text in.
- **Prompt**: what you type to the model.
- **Agent**: a model that can act on its own: run tools, look at the results, and try again.
- **Skill**: written instructions that tell an agent how to do a job well.
- **Hallucination**: a confident answer that the model made up.

## References

1. McCoy RT, Yao S, Friedman D, Hardy MD, Griffiths TL. [Embers of autoregression show how large language models are shaped by the problem they are trained to solve](https://doi.org/10.1073/pnas.2322420121). Proc Natl Acad Sci USA. 2024;121(41):e2322420121.
2. Li Y, Pei Q, Sun M, et al. [CipherBank: exploring the boundary of LLM reasoning capabilities through cryptography challenge](https://aclanthology.org/2025.findings-acl.309). Findings of ACL 2025.
3. Kojima T, Gu SS, Reid M, Matsuo Y, Iwasawa Y. [Large language models are zero-shot reasoners](https://arxiv.org/abs/2205.11916). NeurIPS 2022.
4. Gao L, Madaan A, Zhou S, et al. [PAL: program-aided language models](https://arxiv.org/abs/2211.10435). ICML 2023.
5. Li X, et al. [SkillsBench](https://arxiv.org/abs/2602.12670). arXiv:2602.12670; 2026. Preprint.
6. Handa D, et al. [When "competency" in reasoning opens the door to vulnerability: jailbreaking LLMs via novel complex ciphers](https://arxiv.org/abs/2402.10601). arXiv:2402.10601; 2025. Preprint.
7. Fluri L, Shafran A, Carlini N, et al. [CryptanalysisBench: can LLMs do cryptanalysis?](https://arxiv.org/abs/2607.18538) arXiv:2607.18538; 2026. Preprint.
8. Zheng M, Pei J, Logeswaran L, Lee M, Jurgens D. [When "a helpful assistant" is not really helpful: personas in system prompts do not improve performances of large language models](https://arxiv.org/abs/2311.10054). arXiv:2311.10054; 2024. Preprint.
9. Our experiment: [experiments/llm-cryptanalysis](https://github.com/thorwhalen/cryptology/tree/main/experiments/llm-cryptanalysis), December 2026.
