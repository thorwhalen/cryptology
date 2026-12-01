---
title: "Before you start"
subtitle: "What's in this book, and how to find the parts you want"
---

# Before you start

**Someone hands you a page of scrambled letters. What kind of cipher made it, and how do you break it? This book shows you how codebreakers answer that, with your own head, with pencil and paper, and with a computer.**

## Who it is for

It's written for curious 11 to 13 year olds, the kind who like math competitions and puzzles, and for anyone older who wants the same ideas without the fuss. You don't need to know any cryptography. You don't need any math beyond arithmetic either. Each grown-up idea (clock arithmetic, the sigma sign, a little probability) arrives when it's needed, first in plain words, then in the real notation, then in a worked example.

And you don't need to know how to program. The chapter *Python for codebreakers* starts from the very first line, and if you'd rather use a pencil, you can skip every bit of Python.

## Do not read it from cover to cover

This isn't a novel. Nobody needs every page, and reading it front to back is the slowest way to learn from it. So decide first what you want out of it. Then pick the chapters and sections that get you there, and skip the rest without feeling bad. You can always come back.

| If you want to | Read |
|---|---|
| Understand how codebreaking works, with your head and a pencil | *Brain, pencil or computer?*, then Guide 1, then the guides for the ciphers you like (see the next table). In each guide, skip the **With Python** section. |
| Break ciphers with a computer, writing your own short programs | *Python for codebreakers*, then Guide 1, then any guide: read its big idea and its worked example, then its **With Python** section. |
| Get ready for a codebreaking competition | Guides 1, 2, 3, 4, 5 and 7, in that order, then 6, 8 and 9. Do each method by hand a few times, then use the app and your own programs for the chores, and keep the judging for yourself. |
| Break one kind of cipher you have in front of you | Guide 1, to find out what it is, then the row for its family in the next table. |
| Find out what AI can and can't do with ciphers | *AI as a codebreaker*, the chapter after the guides. It makes most sense after a guide or two, since it uses their words. |

| If you want to break | Read |
|---|---|
| Caesar, affine and substitution ciphers | Guides 2 and 3, then 6 |
| Vigenère and other ciphers with several alphabets | Guides 4 and 5, then 6 |
| Ciphers that move letters instead of changing them | Guide 7, then 6 |
| Big ciphers by computer, and ciphers that work on pairs of letters | Guides 8 and 9 |

Whichever row you pick, read *Brain, pencil or computer?* too. It's short, and it explains how the book decides what you do by hand and what you give to a computer.

## How the book is built

There are nine guides. Each teaches one method of attack and stands on its own, so you can open the book at any of them. Each also teaches its method three ways. **With your head** you get the idea and why it works. **With pencil and paper** you follow a worked example and do exercises by hand. **With a computer** you use the app's tools and a few lines of Python. Every guide has the same shape:

1. **The big idea**, in one paragraph and a picture.
2. **Which ciphers it breaks**, and which it doesn't.
3. **Why it works**, with a small experiment you could do by hand.
4. **The grown-up version**, in the words and notation real cryptanalysts use.
5. **A worked example**, start to finish, with every number shown.
6. **When to try it**, and when not to.
7. **Traps and tips.**
8. **By hand or by computer**: the jobs the method involves, roughly how long each takes by hand, and the tool that does it for you.
9. **With Python**: the same jobs as short Python functions, run on the worked example. Skip it if you're working with a pencil.
10. **Try it yourself**: a few exercises, with the answers at the end of the guide.
11. **Words to know**, and **Going further**.

Two short chapters come before the guides. *Brain, pencil or computer?* is about what a tool gives you and what it takes away. *Python for codebreakers* teaches just enough Python to do a codebreaker's chores in a few lines. One chapter comes after them: *AI as a codebreaker*, where we put today's AI chatbots and agents to the test on ciphers like the ones in this book. And at the very back, every guide's words are collected again, A to Z.

## Brain, pencil or computer?

Every method in this book is taught by hand. That doesn't mean you do everything by hand forever, and it doesn't mean you hand everything to a computer. Do each mechanical job by hand a few times, on different days, so you know what a machine is doing when it does it for you. After that, let the machine do the chores and keep the thinking. The chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs.

## The app, and the code

The book has a companion website, the cryptology app, at **apps.thorwhalen.com/cryptology**. It has tools for measuring and cracking a ciphertext, exercises with a fresh text every time, a family tree of ciphers, a glossary, and Python lessons whose code runs right in the page. All through the book, green boxes like this one point you to the right place in it:

> **In the app:** [The method, step by step](https://apps.thorwhalen.com/cryptology/#/guide) asks you one question at a time about a ciphertext until you reach its family. It's Guide 1, as a walk.

In the PDF, the names in the boxes are links. On paper, type the address above and look for the tool by its name. Other tools (spreadsheets that do the arithmetic, and solvers that just give you the answer) are in each guide's footnotes.

Every Python function in the book also lives in a small package called **cribs**, so you can use the book's tools without typing them in. Run `pip install cribs` on your own computer, or `%pip install cribs` in a Google Colab notebook. Each With Python section links to a Colab notebook with all its code, ready to run and change.

## For the adult helping

The best way to use this book with a young reader is to let them do the work. Read a guide's big idea together, then hand over the pencil for the worked example and the exercises. Ask questions instead of giving answers. "What did you count?" and "What would English look like here?" help more than any hint. Take breaks, too. Forty minutes of real concentration is a lot.

Help them choose their route through the book. What they want out of it decides which chapters they read and how much they do by hand. If they use an AI assistant, ask it to act like a tutor: hints and questions, never the answer to an exercise they're learning from. The chapter *Brain, pencil or computer?* explains why that difference matters so much.
