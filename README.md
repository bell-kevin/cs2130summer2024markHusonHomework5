<a name="readme-top"></a>

# 

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework5/blob/main/pythonCode.PNG)

03 - Homework - Binary representation of data
Due: Tue May 14, 2024 11:59pmDue: Tue May 14, 2024 11:59pm
ungraded
Attempt
Submitted on May 13, 2024 10:12amSubmitted on May 13, 2024 10:12am
NEXT UP: Review Feedback
Attempt 1 Score:N/A
Unlimited Attempts Allowed

For this assignment we are going to write a short program to do the following:

Ask for an integer

Read the integer from the keyboard

Display the binary representation of the integer

Optional:  Repeat the above until the user chooses to quit

You might ask, "how can we get the binary representation???"  The answer is, you are (almost) always using it.  The only time a decimal value is used in in character/string input and output.  Internally all the representations are binary.

We will use the bitwise logical operations to perform this magic.  You may look at the handouts included with the bitstring program, but I'll list them here:

&  - this is bitwise and... each bit is ANDed with the corresponding bit to produce the result

|  - bitwise or performs the OR operation on each pair of bits in the first and second arguments

<< - shift left, not a dance step, it move the bits in the left value by the amount of the right one

>> - shift right, same as the above, only shift them to the right

Make a function that takes an integer as a parameter:

void printBinary(int theValue) {

Inside the function, we will have a loop to check each of the 32 bits in the integer value.  In pseudocode it is:

for (i = 31; i >= 0; i--) {  // note we are looping from high bits to low
    if ((theValue >> i & 1) > 0) { // if the bit at position i is one
        print "1 "     // print a one followed by a space
    } else {      // otherwise the bit is zero
       print "0 "     // print a zero followed by a space
    }
}  // end of the for loop, but we still need to print a newline
print a newline character

NOTE:  We are not actually printing the bits, we are checking to see if they are zero or one and then printing the appropriate character to the screen.  Also, if you are using C++ and Visual Studio, make sure your project is an x64 project, not an x86 project, otherwise there may be some problems with data sizes.  For Java, you can perform exactly the same operations (just be sure to keep the > 0 for the bitwise and inside the loop).

If you don't like for loops, you can also do this with a while loop.  In languages that allow you to use pointers you can print out the bits of any data you have access to read, you just need to know how many bytes you have (all storage is byte addressable in modern machines). 

Make sure to declare a local variable for "i" and your function should work fine.  This is similar to the method needed to print out the sets for the bit string program.  However, in the bit string program we will print out "i" rather than a zero or one, and we will loop from 0 to 9 rather than 31 to 0.

Make sure to comment your code (especially your NAME), and turn it in when  you have it working.

Here is some sample output from a possible programming solution:

Welcome to Waldo's Bitopia program

Please enter an integer to display the bit representation: 255

The bit representation of 255 is:
        0 0 0 0   0 0 0 0   0 0 0 0   0 0 0 0   0 0 0 0   0 0 0 0   1 1 1 1   1 1 1 1

Enter Zero to quit, any other integer to do it again: 1
Please enter an integer to display the bit representation: 1234567

The bit representation of 1234567 is:
        0 0 0 0   0 0 0 0   0 0 0 1   0 0 1 0   1 1 0 1   0 1 1 0   1 0 0 0   0 1 1 1

Enter Zero to quit, any other integer to do it again: 2
Please enter an integer to display the bit representation: -255

The bit representation of -255 is:
        1 1 1 1   1 1 1 1   1 1 1 1   1 1 1 1   1 1 1 1   1 1 1 1   0 0 0 0   0 0 0 1

Enter Zero to quit, any other integer to do it again: 0

Thanks! Have a great day!!

Please ask or attend the help session if you have questions about this assignment.


== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
