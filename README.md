# Ascif
#### This project was made as a final project for CS50P
#### Video Demo: https://youtu.be/pXYplov62t8
#### Description:
**Ascif** is a command line tool that converts GIF files into ASCII art animation. It works by processing each frame of the GIF file, converting it into ASCII art then printing those ASCII converted frames sequentially. The program retains the original animation speed by reading each frame's duration in the GIF and adding a pause of that duration between ASCII art frame.

The tool uses Pillow library to extract frames and their respective durations. Each frame is converted to grayscale and resized to fit the new ASCII pixels. After processing each pixel is mapped to a corresponding ASCII character to get the final ASCII art on the terminal!

The argparse library is used to enable command-line arguments, Allowing users to customize the behavior of the program by passing options.

#### Command Line Arguments:
Ascif supports the following command-line arguments:
<br>
1. filename: <br>
Input the name of the GIF file to convert into ASCII animation.

2. --skip or -s (optional): <br>
Skips the first frame of the GIF, for a better loop on some GIFs.

3. --loop or -l (optional): <br>
Infinitely loop the ASCII art animation.

4. -- reverse or -r (optional): <br>
Reverse the ASCII character contrast mapping.

5. --width or -w (optional): <br>
Set a width for the ASCII art animation shown on the terminal, default is 80.

#### Example usage:
To use Ascif run the program as any other python file with or without the arguments:<br><br>
python project.py hello.gif <br>
python project.py hello.gif -s -l


