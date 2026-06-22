# Lab 6 Overview

This lab again focuses on working with dictionaries and lists.

Today we will use a class to hold information about our pizza shop menu.



Students must fork to their `firstname.lastname.yy-cpsc250-semesterYear` group,
and clone the forked project using Gitlab and Git from the command line.  

Complete the exercises as described in `src/grades.py`.  

> **Work-time policy:**
> - This lab is designed to be completed **during the scheduled lab period**.
> - You must make **substantial, visible progress** during lab (planning, commits, implementation, testing).
> - **Working outside of the lab period is NOT permitted** unless you receive **explicit permission from the lab instructor**.
>   - If permission is granted, you may only do the specific work authorized, and you must document what you did (commit messages).
> - If you leave without demonstrating meaningful progress, you should assume you have not earned participation credit for that day.
>
> **Academic integrity:**
> - Accessing prior-semester solutions (yours or anyone else’s) or solution sources (Chegg, Docsity, GitHub solution dumps, etc.) is prohibited and may result in a CHECS referral.
> - You may use references for **general syntax/usage** (e.g., Python string formatting or reading a file) but not for lab-specific design or code.
> - AI tools (including ChatGPT-style tools) may be used only for **generic syntax questions**. Using AI to design your solution, write lab-specific code, or debug lab-specific logic is not allowed.
> - During lab, you may not use your phone or any device other than the lab computer.

You are expected to practice good problem solving skills on this assignment.


## Assignment

In the `data` folder (remember to set your working directory correctly), there is a file called `menu.txt`.

This file uses `;` and `,` to separate data into fields.
Look at, but do *NOT* modify this file.

You will need to read this data in, skipping lines with '#' or blank lines as comments.

Create a `Pizza` class to hold the data.
You will need an appropriate constructor (`__init__`) and attributes to hold the data.
Think carefully about the type of each attribute, but the types may change depending on usage


Write a `get_menu(file_path)` function that returns a dictionary of `{name: instance}` pairs,
and stores all the relevant data.

Write an `get_order` function that returns an `Order` instance for a particular size
of Pizza with the specific price based on any customizations.
The Order class will look similar to Pizza, but have a specific size and price versus different
sizes and prices of the Menu, and will list all included toppings.

Think of Order as showing the kitchen what to put on a specific pizza, and cashier what to charge.
With order you can add additional toppings, but we will keep it simple today, and
not handle removing toppings from specialty pizzas.  There will be a flat $2/topping charge
for additional toppings on all pizzas.

### Hints

* Think first.
* Do a high level design first (and put in comments with commit)
  * You are free to change this design as you go, but we expect a good faith effort at start
* Code incrementally
  * Test as you go.
  * e.g., just read in data and validate that you are handling correctly before worrying about creating Pizza instances

-----

The grading is based participation and your correctness score with unit tests:
1. Participation (40 pts)
  * Based on good effort and progress *during the lab period*
  * You are not allowed to leave early unless you demonstrate the solution
  * You are required to do your design and do a commit with just comments before starting to code. (20 points)
    * This design does not require detailed text, just a step-by-step plan as comments in script.

2. Grading (60 points)
   * 20% Style from grader script (only after getting at least 50% from correctness)
   * 10% Correctness from grader script
   * 30% correct demonstration to TA
     * If you do not finish during the lab period, you may only continue with explicit instructor permission
     * Use lab time efficiently; the expectation is substantial progress during the lab period.
     * Partial points are at discretion of TA based on neatness and organization
     * 25 points are related to the basic `Pizza` and `get_menu` functionality
       * 5 read file and create correct number of instances of Pizza
       * 5 populate Pizza attributes correctly (i.e., parse the file correctly and assign to attributes)
       * 5 handle variations in specifying size and names (e.g. Large, large, L, etc ...) in lookups
       * 5 neatly print menu with all items correct
       * 5 code organization and professionalism
     *  5 points are related to correctly calculating the `get_order` with price


Good luck and have fun!

## Grading (100 points)

 * 40 points correctness (as measured by unit tests AND demonstration to TA)
   * 10 points unit tests (this is just a minimal test)
   * 30 points TA graded
 * 20 points style (as measured by grader script)
 * 40 points significant participation during lab
   * initial design (20 points)
   * effort and progress during lab (20 points)
