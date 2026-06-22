# Lab 12 - NumPy, Matplotlib, and tkinter Oh My!

For this lab, you will be given overall requirements, but you must come up with intermediate steps yourself.

Read this README carefully before starting.

Submissions will NOT be graded by WebCat.  

It will be up to you to test and be confident in your work.
Think about testing strategy as part of your design.

You are required to demonstrate your code to the lab instructor for your final grade.

> NOTE: You should complete most of this during the lab period.
> Work inside AND outside of class is subject to the following restrictions.
> The work is your own independent work without reference to any resources other than:

* Zybooks
* https://student-gitlab.sec.cnu.edu   - your personal CS250 repo's only
  * You *are* allowed to reference your prior projects
* https://web-cat.cs.vt.edu    - your webcat submissions
* https://docs.python.org/3/
* https://docs.python.org/3/library/stdtypes.html?highlight=str#str ('str')
* https://docs.python.org/3/library/stdtypes.html#str.format (`format`)
* https://docs.python.org/3/library/string.html (`string` module)

> You are expected to show incremental progress throughout the lab.
> Accessing prior semester solutions of your own or anyone else's, including online tutoring sites such as
> (but not limited to) Chegg, Docsity, StackOverflow, ChatGPT or other is strictly
> forbidden and warrants a CHECS referral.
>
> Reference to StackOverflow for general questions (e.g. how to format a string) is allowed.
>
> You are only allowed to have general discussions (e.g. how to format a string) under empty hands rules.
> The design and implementation should be your own work.

## Instructions

In this file we will create a GUI that will allow us to graph a function interactively.
You will use the Tkinter library to create the GUI and  the matplotlib library to graph the function. 
I strongly recommend using NumPy to evaluate the function as it will make your life significantly easier.

There must be a text box where the user can enter the function. E.g. "x**2 + 2"
* The function should be evaluated using the eval() function. This will take a string and evaluate it as a python expression.
* The function will be graphed using the matplotlib library.
* The user will be able to enter the min and max values for the x-axis.
* The user should be able to specify the number of points to graph.
* Each of these should have appropriate tkinter labels so the user knows what to enter.
* The user should be able to use the following operators: +, -, *, /, **, sin, cos, tan, log, exp, sqrt
  * Some of these will require modifying the function string before evaluating it.
* There is one challenge task that is worth 5 points:
  * The user should be able to plot multiple functions on the same graph with the function in the legend.
  * You should also be able to clear the graph and start over.
* If the user enters an invalid function, the program should not crash.
* There is an example in `matplotlib_tkinter_example.py` showing how to graph a function in a tkinter window.
* GUI should be well organized and easy to use.

You should use a layout manager such as grid layout to organize the widgets.

When you click the graph button, the function will be graphed in the tkinter window.
To do this, you will need to create a canvas widget and use the matplotlib library to graph the function in the canvas.
You will need to use the matplotlib.backends.backend_tkagg.FigureCanvasTkAgg class to do this. Example code is provided in `matplotlib_tkinter_example.py`.


## Grading

 * In class grading for today (50 points)
   * 20 points: Initial program design written as text comments in your python file
     * These comments should show your initial thoughts on program division and possible functions
     * They should highlight plan for incremental development and testing as you go (do NOT try to write whole program)
     * Commit this *before* starting to code
     * You are *NOT* stuck with the initial design; you may modify as you begin and test program
     * This design is required by end of lab period
   * 15 points: At least three significant commits are made during lab class period showing progress and original thought
   * 15 points: Points assigned based on in-class progress at discretion of the instructor based on productive use of time

 * Final Grading (50 points)
   * 30 points: Program is functional and meets all requirements listed above
     * This includes having a subjectively reasonable layout (e.g. not a single column of widgets. Up to lab instructor's discretion)
   * 5 points: The challenge task is completed
   * 5 points: Main program lines are commented thoroughly (At least 5 comments are present in code (not the ones I have already written in the example code)
   * 10 points: Proper Git usage with frequent commits and relevant commit messages showing incremental progress at regular intervals
     * A single commit of a significant fraction of solution is not allowed
     * You are expected to make regular commits showing incremental progress
     * Commit messages should be relevant to the task completed and tested
     * Make commits after code changes, and prior to testing, and after significant bug fixes
     * If it's not on GitLab, you were not working on it!
