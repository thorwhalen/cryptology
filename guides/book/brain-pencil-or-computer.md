---
title: "Brain, pencil or computer?"
subtitle: "What a tool gives you, what it takes away, and how to choose"
---

# Brain, pencil or computer?

**When a tool does part of the work, you gain something and you lose something. By the end of this chapter you'll know what, which parts of codebreaking are worth doing by hand (and how many times), and which to hand to a computer.**

## Long division

Suppose you need to know what 7,834 divided by 46 is. You could do it with a pencil. That takes a few minutes and some care, and you might slip a digit. Or you could use a calculator, which takes three seconds and doesn't slip.

Nobody wants the answer to a division for its own sake. You want it because it tells you something: how many buses the school trip needs, say, or whether a cipher's length divides by 5. Doing it by hand slows that down, along with everything else you meant to do that afternoon. So I use the calculator, and I think you should too.

But that's only half the story. Suppose you'd never done a long division yourself. Then you wouldn't know the answer should be a bit less than 200. Type 4.6 instead of 46, get 1,703, and you wouldn't blink. You also wouldn't know what a remainder is, or why some lengths divide by 5 and others don't. A calculator is safe in the hands of someone who knows roughly what it ought to say.

Researchers have studied this for forty years. In school math, calculators used *alongside* learning arithmetic didn't, in most grades, make students worse at pencil arithmetic. They often made them better at solving problems, because there was more time left for the thinking. The trouble starts when a tool does the very thing you're trying to learn. And that's the whole question of this chapter: **which part is the chore, and which part is the thing you came to learn?**

## Two ends of a line

Picture all the ways you could break a cipher, laid out on a line.

At one end, you paste the ciphertext into an AI assistant and type "solve it". A minute later you have the answer. As a way to get the answer, that's perfect. As a way to learn, it's worth nothing. You know the answer, and you know no more about ciphers than you did before.

Is that just a hunch? No. In a big experiment with about a thousand high school students, some practiced math with an AI that gave them answers. Their practice scores shot up. Then everyone took a test without the AI, and those students did *worse* than students who'd practiced with no AI at all, by about 17%. Worse still, they didn't notice. People who learn with an answer machine feel they've learned more than they have.

The same AI, set up to give hints and ask questions instead, didn't do that damage. Other studies found that a well-designed AI tutor, one that makes you do the thinking, helped students learn more in less time than a good class did. Same tool. What it was asked to do made all the difference.

At the other end of the line, you do everything by hand. You count every letter with tally marks. You copy the text in rows on squared paper, cut it into strips with scissors, slide the strips around, glue them down, and try again. That gives you something real. Things you work out yourself stick far better than things you read, and moving real strips of paper helps you remember how a method works. You also come to love any tool that takes the boring part away.

But it costs time, and the payoff shrinks fast. The first time you count the letters of a ciphertext, you learn a lot. The fifth time, you learn almost nothing (except perhaps that you're bored, and bored people learn less). In one study, students who did three times as many practice problems in one sitting remembered no more, a week or a month later, than students who did a third as many. Coming back to the same idea on another day did much more.

Neither end of the line is where you want to be. The question is where in between.

## Every old way was once a new technology

People have argued about this for a very long time. In Plato's dialogue *Phaedrus*, written about 2,400 years ago, Socrates worries that writing will make people forgetful. They'll trust marks on a page instead of their own memory [1]. Was he wrong? Not really. Most of us know far less by heart than people who couldn't read. But writing also gave us libraries, science, and this book.

About 1,900 years later, an abbot named Johannes Trithemius wrote *In Praise of Scribes*. In it he argued that monks should keep copying books by hand instead of trusting the new printing press. He had it printed [2].

Socrates' worry has a modern version. People who use GPS for every trip remember routes worse than people who read maps. When a machine always finds the way, you never build the map in your head. Writing cost us something, and so did printing and GPS, and each gave back more than it took. Whatever you think of as "the old way" was once somebody's new way, and it had a price too.

## Codebreakers have always used machines

Codebreaking settled this argument before almost anyone else. During the Second World War, the codebreakers at Bletchley Park in England didn't break Enigma with pencils alone. Alan Turing, whose ideas still define what a computer is [3], designed the Bombe. It checked possible Enigma settings far faster than any room full of people could [4]. To break a different German cipher, the engineer Tommy Flowers built Colossus, one of the first electronic computers in the world [5]. Some of the very first computers were built for exactly this job.

Today a professional facing a classical cipher would hand it to a computer, or to an AI assistant with all the modern codebreaking programs at hand, and talk with it about what it finds. If all you want is the answer, that's how to get it. Guide 8, *Scoring and hill climbing*, shows how those programs work, and the chapter *AI as a codebreaker*, after the guides, puts today's AI to the test.

But watch what happens to experts who hand their work over. Airline pilots who fly with the autopilot on most of the time keep the skills in their hands. What they get worse at is the thinking part: keeping track of where they are and what comes next. People who work with machines also start trusting them too much, and stop checking. The skill that fades first is judging, and that's the one you need most when the machine is wrong.

## What a tool gives, and what it takes

So a tool is a trade. Here's what you get:

- Time. An hour a tool saves is an hour for something else: another cipher, another method, or the bird's-eye view of how ciphers relate.
- No slips. A computer counts 600 letters without losing its place.
- Attention left over for the part that needs a mind. What kind of cipher is this? Does this decrypt make sense?
- Range. With tools, you can meet twenty ciphers in the time it takes to break one by hand.

And here's what you can lose:

- The thinking, along with the chore. Then you learn nothing, and feel as if you did.
- Intuition. If you've never watched E pile up in a tally, a bar chart of letter counts is just a picture.
- Skills you used to have, judgement first. This is called **deskilling**.
- Healthy doubt. If you can't tell what the answer should look like, you can't tell when a tool is wrong.

Neither list wins. The trick is to know what's on the table each time you reach for a tool, and to choose on purpose.

## So how much by hand?

Here's the rule this book follows. It's close to what the studies above found.

1. **Have a go first.** Before you read how a method works, try the ciphertext yourself for a few minutes. Getting stuck is fine. It makes the explanation stick when it comes.
2. **Then follow a worked example.** Being shown one step by step, then trying it, beats working everything out alone.
3. **Do the method by hand two or three times, on different days**, until you can explain each step and guess roughly what a computer would say. By then, doing it by hand has mostly stopped paying off. That point comes sooner than you might think.
4. **Then hand over the chore**: the counting, the shifting, the rewriting. Let a tool do it, or a program you wrote yourself.
5. **Keep the judging for yourself.** Which cipher is it? Is this key right? Does this read like English? A tool can't learn that for you, and it fades if you never use it.
6. **Come back now and then.** Once in a while, do a small one by hand again, so the skill doesn't quietly disappear.

Doing chores by hand doesn't make you cleverer in general. It makes you better at that chore. So do them by hand to understand them, not for the exercise.

## Where do you want to be?

There's a lot to cover. The nine guides in this book meet more than a dozen kinds of cipher, each with its own attack. A competition season lasts a few months, and you have school, sport and friends too. Every hour you spend repeating a chore is an hour you don't spend on the next family of ciphers. Go too wide, though, and you'll know the names of twenty ciphers without being able to break one.

So what's the perfect mix? Nobody can tell you, because it depends on what you want. If you want to understand how codebreaking works, go deep on a few methods by hand and use tools for the rest. If you want to compete, you need range, so hand over the chores early and keep your judgement sharp. If you want to build your own tools, the computer *is* where the learning happens: writing the program is your by-hand version.

Any of these can be right. What's wrong is drifting into one without noticing what you traded for it.

## How this book helps you choose

Each guide teaches its method three ways, so you can pick:

- **With your head**: the idea, why it works, and what to look for. This part never goes out of date.
- **With pencil and paper** (and sometimes scissors and glue): a worked example with every number shown, and exercises to do by hand.
- **With a computer**: the app's tools, spreadsheets that do the arithmetic while you watch, and short Python programs you can run and change.

Each guide also has a section called **By hand or by computer**. It's a table of the jobs the method involves, roughly how long each takes by hand, and the tools that do it for you. The tools come in three kinds. *Tools to learn with* are the cryptology app's tools and exercises, and the spreadsheets. They show their working, so you can see what the method does. *Tools that just do it* are solvers: a ciphertext goes in, the answer comes out. Use them when the answer is all you need, and never on an exercise you're trying to learn from. And then there are *your own programs*. A tool you wrote yourself is one you understand completely, and the book's Python shows you how, a few lines at a time.

The green boxes in the guides point into the app, and the footnotes point to the other tools.

## For the adults

AI is the first tool that can do the *thinking* step of almost any school exercise, not only the arithmetic. The best evidence so far, from randomized experiments, says that using it to get answers raises practice scores and lowers learning, and that learners don't notice. The same technology, set up as a tutor that asks questions and holds back answers, is among the most effective teaching aids ever measured. Which way it goes depends on how it's designed, and on what we ask of it.

The opposite mistake is just as easy to make. Manual practice has steep diminishing returns. Learning curves flatten fast, piling up repetitions in one sitting barely helps, and unguided struggle loses to being shown a worked example first. A child who spends a whole afternoon tallying letters has learned something, but much less than an afternoon's worth.

Professionals who hand work to machines lose the judgement parts of their skill first, and start trusting the machine too much. So the parts to keep human are the decisions: which cipher, which method, is this answer right? Those happen to be the parts that make codebreaking fun.

Should we go deep or wide? The research has no clean answer. Depth on a few core topics predicted later success in science, and early breadth predicted top performance in sport. My bet for this book is a few deep, by-hand anchors for each idea, with tool-supported breadth around them.

This book grew around an app I made so that some kids I was teaching could get from meeting the ideas to playing with them, quickly. Should they count letters by hand? A few times, yes, on different days, so they know what a letter count is and what the computer does for them. Then the computer counts, and they think. I believe the payoff from doing chores by hand drops off early, earlier than most curricula assume. A cryptanalysis course should be built around the best tools available, with the pencil kept for the moments when it teaches something a tool can't. But I want them, and you, to make that trade knowingly: to see what's gained and what's lost, and to decide where you want to be.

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
