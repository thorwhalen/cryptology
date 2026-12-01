---
title: "Brain, pencil or computer?"
subtitle: "What a tool gives you, what it takes away, and how to choose"
---

# Brain, pencil or computer?

**By the end you know what you gain and what you lose when a tool does part of the work, which parts of codebreaking are worth doing by hand, how many times, and which to hand to a computer.**

## Long division

Suppose you need to know what 7,834 divided by 46 is. You could do it with a pencil: it takes a few minutes and some care, and you might slip a digit. Or you could use a calculator, which takes three seconds and does not slip.

Nobody needs the answer to a division for its own sake. You want it because it tells you something: how many buses the school trip needs, or whether a cipher's length divides by 5. Doing it by hand slows down that purpose, and every other purpose you had that afternoon. So I use the calculator, and I think you should too.

But that is only half the story. If you had never done a long division yourself, you would not know that the answer should be a bit less than 200, so you would not notice if you typed 4.6 instead of 46 and got 1,703. And you would not know what a remainder is, or why some lengths divide by 5 and others do not. The calculator is safe in the hands of someone who knows roughly what it should say.

Researchers have studied this for forty years. In school mathematics, calculators used *alongside* learning arithmetic did not, in most grades, make students worse at arithmetic with a pencil, and often made them better at solving problems, because they had more time for the thinking. The trouble starts when a tool does the very thing you are trying to learn. That is the whole question of this chapter: **which part is the chore, and which part is the thing you came to learn?**

## Two ends of a line

Picture all the ways you could break a cipher, laid out on a line.

At one end, you paste the ciphertext into an AI assistant and say "solve it". A minute later you have the answer. For the task, that is perfect: fast, right, effortless. For learning, it is nothing at all. You know the answer, and you know no more about ciphers than before.

This is not just a guess. In a large experiment with about a thousand high school students, some practiced mathematics with an AI that gave them answers. Their practice scores went up a lot. Then everyone took a test without the AI, and those students did *worse* than students who had practiced with no AI at all, by about 17%. Worse still, they did not notice: people who learn with an answer machine feel they have learned more than they have. The same AI, set up to give hints and ask questions instead of answers, did not do that damage. And other studies found that a well-designed AI tutor, one that makes you do the thinking, helped students learn more in less time than a good class. The tool was the same. What it was asked to do made all the difference.

At the other end of the line, you do everything by hand: count every letter with tally marks, copy the text in rows on squared paper, cut it into strips with scissors, slide the strips about, glue them down, try again. That gives you something real. Things you work out yourself stick far better than things you read, and moving real strips of paper helps you remember how a method works. You also come to appreciate any tool that takes the boring part away.

But it costs time, and the returns drop fast. The first time you count the letters of a ciphertext, you learn a lot. The fifth time, you learn almost nothing, except perhaps that you are bored, and boredom goes with learning less. In one study, students who did three times as many practice problems in one sitting remembered no more a week or a month later than students who did a third as many. Coming back to the same idea on another day did much more.

Neither end of the line is where you want to be. The question is where in between.

## Every old way was once a new technology

People have argued about this for a long time. In Plato's dialogue *Phaedrus*, written about 2,400 years ago, Socrates worries that writing will make people forgetful: they will trust marks on a page instead of their own memory [1]. He was not wrong. Most of us remember far less by heart than people who could not read. But writing gave us libraries, science, and this book.

About 1,900 years later, the abbot Johannes Trithemius wrote *In Praise of Scribes*, arguing that monks should keep copying books by hand rather than trust the new printing press. He had it printed [2].

Socrates' worry has a modern version. People who use GPS for every trip remember routes worse than people who read maps, because when a machine always finds the way, you never build the map in your head. Writing, printing and GPS each cost us something and gave us more. Whatever you think of as "the old way" was someone else's new way, and it had a price too.

## Codebreakers have always used machines

Codebreaking is where this argument was settled first. During the Second World War, the codebreakers at Bletchley Park in England did not break Enigma with pencils alone. Alan Turing, whose ideas still define what a computer is [3], designed the Bombe, a machine that checked possible Enigma settings far faster than any room of people could [4]. To break a different German cipher, the engineer Tommy Flowers built Colossus, one of the first electronic computers in the world [5]. Some of the first computers were built for exactly this job: breaking codes.

Today a professional facing a classical cipher would give it to a computer, or to an AI assistant that has all the modern codebreaking programs at hand, and talk to it about what it finds. If all you want is the answer, that is the way to get it. Guide 8, *Scoring and hill climbing*, shows how such programs work.

But watch what happens to experts who hand work over. Airline pilots who fly with the autopilot on most of the time keep the skills of their hands, but they get worse at the thinking part: keeping track of where they are and what comes next. People who work with machines also start trusting them too much, and stop checking. The skill that fades first is the judging, and that is the one you most need when the machine is wrong.

## What a tool gives, and what it takes

So a tool is a trade. On one side:

- **It saves time.** An hour a tool saves is an hour for something else: another cipher, another method, the bird's-eye view of how ciphers relate.
- **It does not slip.** A computer counts 600 letters without losing its place.
- **It frees your attention** for the part that needs a mind: what kind of cipher is this? Does this decrypt make sense?
- **It lets you go wide.** With tools, you can meet twenty ciphers in the time it takes to break one by hand.

On the other side:

- **It can take the thinking**, not just the chore, and then you learn nothing, while feeling that you did.
- **It stops you building intuition.** If you have never seen E pile up in a tally, a bar chart of letter counts is just a picture.
- **It wears down skills you used to have**, judgement first. That is called **deskilling**.
- **It invites too much trust.** If you cannot tell what the answer should look like, you cannot tell when a tool is wrong.

Neither list wins. The skill is to know which items are on the table each time you reach for a tool, and to choose on purpose.

## So how much by hand?

Here is the rule this book follows, and it is close to what the research suggests:

1. **Have a go first.** Before you read how a method works, try the ciphertext yourself for a few minutes. Getting stuck is fine: it makes the explanation stick when it comes.
2. **Then follow a worked example.** Being shown one step by step and then trying it beats working everything out alone.
3. **Do the method by hand two or three times, on different days**, until you can explain each step and predict roughly what a computer would say. That is when the returns of doing it by hand have mostly run out, and it comes sooner than you might think.
4. **Then hand over the chore**: the counting, the shifting, the rewriting. Let a tool do it, or a program you wrote yourself.
5. **Keep the judging for yourself.** Which cipher is it? Is this key right? Does this read like English? That is the part a tool cannot learn for you, and the part that fades if you never use it.
6. **Come back now and then.** Once in a while, do a small one by hand again, so the skill does not quietly disappear.

Doing chores by hand does not make you cleverer in general; it makes you better at that chore. So do them by hand for the understanding, not for the exercise.

## Where do you want to be?

There is a lot to cover. The nine guides in this book meet more than a dozen kinds of cipher, each with its own attack. A season of a competition lasts a few months, and you have school, sport and friends too. Every hour you spend repeating a chore is an hour you do not spend on the next family of ciphers. Go too wide, though, and you know the names of twenty ciphers without being able to break one.

Nobody can tell you the perfect mix, because it depends on what you want. If you want to understand how codebreaking works, go deep on a few methods by hand and use tools for the rest. If you want to compete, you need breadth, so hand over the chores early, and keep the judgement sharp. If you want to build your own tools, the computer *is* where the learning happens, and writing the program is the by-hand version.

What matters is to know what you are trading. Be clear about what each choice gains and what it loses, and about where you want to end up.

## How this book helps you choose

Each guide teaches its method three ways, so you can pick:

- **With your head**: the idea, why it works, and what to look for. This part never goes out of date.
- **With pencil and paper** (and sometimes scissors and glue): a worked example with every number shown, and exercises to do by hand.
- **With a computer**: the app's tools, spreadsheets that do the arithmetic while you watch, and short Python programs you can run and change.

Each guide also has a section called **By hand or by computer**: a table of the jobs the method involves, roughly how long each takes by hand, and the tools that do it for you. Tools come in three kinds:

- **Tools to learn with**: the cryptology app's tools and exercises, and the spreadsheets. They show their working, so you can see what the method does.
- **Tools that just do it**: solvers that take a ciphertext and return the answer. Use them when the answer is all you need, and never on the exercise you are trying to learn from.
- **Your own programs**: a tool you wrote yourself is one you understand completely. The book's Python shows you how, a few lines at a time.

The green boxes in the guides point into the app, and the footnotes point to the other tools.

## For the adults

AI is the first tool that can do the *thinking* step of almost any school exercise, not only the arithmetic. The best evidence so far, from randomized experiments, says that answer-giving use raises practice scores and lowers learning, and that learners do not notice. The same technology, set up as a tutor that asks questions and holds back answers, is among the most effective teaching aids ever measured. The design decides which way it goes, and so does what we ask of it.

The opposite mistake is just as easy to make. Manual practice has steep diminishing returns: learning curves flatten fast, piling up repetitions in one sitting barely helps, and unguided struggle loses to being shown a worked example first. A child who spends a whole afternoon tallying letters has learned something, but much less than an afternoon's worth.

Professionals who hand work to machines lose the judgement parts of their skill first, and start trusting the machine too much. So the parts to keep human are the decisions: which cipher, which method, is this answer right? Those are also the parts that make codebreaking fun.

Should we go deep or wide? The research has no clean answer: depth on a few core topics predicted later success in science, and early breadth predicted top performance in sport. My bet for this book is a few deep, by-hand anchors for each idea, and tool-supported breadth around them.

This book was composed around an app I made to get some kids I was teaching from meeting the ideas to playing with them, quickly. Should they count letters by hand? A few times, yes, on different days, so that they know what a letter count is and what the computer does for them. Then the computer counts, and they think. I believe the returns of doing chores by hand drop off early, earlier than most curricula assume, and that a cryptanalysis course should be built around the best tools available, with the pencil kept for the moments when it teaches something a tool cannot. But I want them, and you, to make that trade knowingly: to see what is gained and what is lost, and to decide where you want to be.

## Words to know

- **Deskilling**: losing a skill because a tool now does that job for you.
- **Cognitive offloading**: handing part of your thinking or remembering to a tool, such as a calculator, a list or a GPS.
- **Automation bias**: trusting a machine's answer too much, so you stop checking it.
- **Diminishing returns**: each extra hour or repetition giving less than the one before.
- **Spaced practice**: coming back to the same thing on different days, instead of repeating it many times in one go.
- **Worked example**: a problem solved step by step for you to follow, before you try one yourself.
- **Solver**: a program that takes a ciphertext and returns the answer.
- **Bombe**: the machine Alan Turing designed at Bletchley Park to find Enigma settings.
- **Colossus**: one of the first electronic computers, built by Tommy Flowers at Bletchley Park to break the Lorenz cipher.

## References

1. Plato. [Phaedrus](https://www.gutenberg.org/ebooks/1636), 274c-275b. Translated by Benjamin Jowett. Project Gutenberg.
2. Trithemius J. In Praise of Scribes (De laude scriptorum), 1492; see [Johannes Trithemius](https://en.wikipedia.org/wiki/Johannes_Trithemius), Wikipedia.
3. Turing AM. [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230). Proceedings of the London Mathematical Society. 1937;s2-42(1):230-265.
4. [Bombe](https://en.wikipedia.org/wiki/Bombe), Wikipedia.
5. [Colossus computer](https://en.wikipedia.org/wiki/Colossus_computer), Wikipedia.
