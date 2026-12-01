---
title: "Before you start"
subtitle: "How this book works, and how to pick the parts you need"
---

# Before you start

**This book teaches you how codebreakers think: how to look at a page of scrambled letters, work out what kind of cipher made it, and then break it, with your own head, with pencil and paper, and with a computer.**

## Who it is for

It is written for curious 11 to 13 year olds, the kind who enjoy math competitions and puzzles, and for anyone older who wants the same ideas without the fuss. You do not need to know any cryptography. You also do not need any math beyond arithmetic: every grown-up idea (clock arithmetic, the sigma sign, a little probability) is introduced when it is needed, in plain words first, then in the real notation, then with a worked example. You do not need to know how to program either: the chapter *Python for codebreakers* starts from the first line, and you can skip every bit of Python if you prefer a pencil.

## Do not read it from cover to cover

This is not a novel. Nobody needs every page, and reading it from start to finish is the slowest way to learn from it. Decide first what you want to get out of it, then pick the chapters and the sections that serve that, and skip the rest without guilt. You can always come back.

| If you want to | Read |
|---|---|
| Understand how codebreaking works, with your head and a pencil | *Brain, pencil or computer?*, then Guide 1, then the guides for the ciphers you like (see the next table). In each guide, skip the **With Python** section. |
| Break ciphers with a computer, writing your own short programs | *Python for codebreakers*, then Guide 1, then any guide: read its big idea and its worked example, then its **With Python** section. |
| Get ready for a codebreaking competition | Guides 1, 2, 3, 4, 5 and 7, in that order, then 6, 8 and 9. Do each method by hand a few times, then use the app and your own programs for the chores, and keep the judging for yourself. |
| Break one kind of cipher you have in front of you | Guide 1, to find out what it is, then the row for its family in the next table. |

| If you want to break | Read |
|---|---|
| Caesar, affine and substitution ciphers | Guides 2 and 3, then 6 |
| Vigenère and other ciphers with several alphabets | Guides 4 and 5, then 6 |
| Ciphers that move letters instead of changing them | Guide 7, then 6 |
| Big ciphers by computer, and ciphers that work on pairs of letters | Guides 8 and 9 |

Read *Brain, pencil or computer?* whichever row you pick: it is short, and it explains how this book decides what to do by hand and what to hand to a computer.

## How the book is built

There are nine guides. Each one teaches one method of attack, and each one stands on its own, so you can open the book at any guide. Each teaches its method three ways: **with your head** (the idea and why it works), **with pencil and paper** (a worked example and exercises by hand) and **with a computer** (the app's tools, and a few lines of Python). They all have the same shape:

1. **The big idea**, in one paragraph and a picture.
2. **Which ciphers it breaks**, and which it does not.
3. **Why it works**, with a small experiment you could do by hand.
4. **The grown-up version**: the notation and words that real cryptanalysts use.
5. **A worked example**, start to finish, with every number shown.
6. **When to try it**, and when not to.
7. **Traps and tips.**
8. **By hand or by computer**: the jobs the method involves, roughly how long each takes by hand, and the tool that does it for you.
9. **With Python**: the same jobs as short Python functions, run on the worked example. Skip it if you are working with a pencil.
10. **Try it yourself**: a few exercises, with the answers at the end of the guide.
11. **Words to know**, and **Going further**.

Before the guides come two short chapters: *Brain, pencil or computer?*, on what a tool gives you and what it takes, and *Python for codebreakers*, which teaches just enough Python to do a codebreaker's chores in a few lines. All the words from every guide are collected again, A to Z, at the back of the book.

## Brain, pencil or computer?

This book teaches every method by hand, but it does not ask you to do everything by hand forever, and it does not hand everything to a computer either. Do each mechanical job by hand a few times, on different days, so you know what a machine does when it does it for you; after that, let the machine do the chores, and keep the thinking for yourself. The chapter *Brain, pencil or computer?* explains why, and what each choice gains and costs.

## The app, and the code

The book has a companion website, the cryptology app, at **apps.thorwhalen.com/cryptology**. It has tools for measuring and cracking a ciphertext, exercises with fresh texts every time, a family tree of ciphers, a glossary, and Python lessons whose code runs right in the page. Throughout the book, green boxes like this one point to the right place in it:

> **In the app:** [The method, step by step](https://apps.thorwhalen.com/cryptology/#/guide) asks one question at a time about a ciphertext and leads you to its family, which is Guide 1 as a walk.

In the PDF, the names in the boxes are links. On paper, type the address above and find the tool by its name. Other tools (spreadsheets that do the arithmetic, and solvers that just give the answer) are in each guide's footnotes.

Every Python function in the book is also in a small package called **cribs**, so you can use the book's tools without typing them in: `pip install cribs` on your own computer, or `%pip install cribs` in a Google Colab notebook. Each With Python section links to a Colab notebook with all of its code, ready to run and change.

## For the adult helping

The best way to use this book with a young reader is to let them do the work. Read a guide's big idea together, then hand over the pencil for the worked example and the exercises. Ask questions rather than giving answers: "What did you count?" and "What would English look like here?" are more useful than any hint. Breaks help: forty minutes of real concentration is a lot.

Help them choose their route through the book, too: what they want out of it decides which chapters to read, and how much to do by hand. If they use an AI assistant, ask it to behave like a tutor, giving hints and asking questions, never the answer to the exercise they are learning from: the chapter *Brain, pencil or computer?* explains why that difference matters so much.
