import time
import os
import sys
import argparse
from PIL import Image, ImageSequence

def main():
    
    # ascii_chars = list("Ñ@#W$9876543210?!abc;:+=-,_ ")
    # emoji_chars = list("⬛🖤🪨🍫🥔🐻🍞🌕🍋⚪✨⬜") remove * 0.5 from resize
    ascii_chars = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", ".", " "]

    gif_name, gif_width, toSkip, toLoop, toReverse,  = manage_args()

    frames, durations = open_gif(gif_name, gif_width, toSkip)

    if toReverse:
        ascii_frames = frame_to_ascii(frames, ascii_chars)
    else:
        ascii_frames = frame_to_ascii(frames, ascii_chars[::-1])

    display_ascii_gif(ascii_frames, durations, toLoop)

def manage_args(args_list=None):

    parser = argparse.ArgumentParser( prog='ProgramName', description='The program coverts GIFs into ascii animation')

    parser.add_argument('filename', help="Input the name of the GIF file to convert into ascii animation")
    parser.add_argument('-w', '--width', help="change the width of the ascii animation shown on the terminal, default is 80", type=int, default=80)
    parser.add_argument('-s', '--skip', action="store_true", help="skip the first frame of the GIF, for a better loop on some GIFs")
    parser.add_argument('-l', '--loop', action="store_true", help="infinitely loop the ascii animation")
    parser.add_argument('-r', '--reverse', action="store_true", help="reverse the ascii character contrast mapping")
    
    args = parser.parse_args(args_list if args_list is not None else None)
    
    return args.filename, args.width, args.skip, args.loop, args.reverse

def open_gif(name, width, toSkip):
    frames = []
    durations = []
    try:
        if ".gif" != name.lower()[-4:]:
            raise ValueError("Not a gif file, input a valid gif file only!")

        with Image.open(name, "r") as gifs:
            for x in ImageSequence.Iterator(gifs):
                durations.append(x.info.get("duration", 100))
                frames.append(x.resize((width, int(x.height * width / x.width * 0.5))).convert("L"))

    except FileNotFoundError:
        raise FileNotFoundError("No such file or directory found, input a valid file name!")

    except ValueError:
        raise ValueError("Not a GIF file, Input a valid GIF file only!")

    if toSkip:
        if len(frames) > 1:
            frames.pop(0)
            durations.pop(0)

    return frames, durations

def frame_to_ascii(frames, ascii_chars):

    frames_ascii = []

    for frame in frames:
        pixels = frame.getdata()
        ascii_pixels = "".join([ascii_chars[pixel * len(ascii_chars) // 256] for pixel in pixels])
        formatted_ascii_pixels = "\n".join([ascii_pixels[x:x+frame.width] for x in range(0, len(ascii_pixels), frame.width)])
        frames_ascii.append(formatted_ascii_pixels)

    return frames_ascii

def display_ascii_gif(ascii_frames, durations, toLoop):
    while True:
        for index in range(len(durations)):
            clear_terminal()
            print(ascii_frames[index], end="")
            time.sleep(durations[index]/1000)
        if not toLoop:
            break
    
def clear_terminal():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

if __name__=="__main__":
    main()