import sys
from project import manage_args, open_gif, frame_to_ascii
from PIL import Image
import pytest

"""
def main():
    try:
        test_manage_args()
        test_open_gif()
        test_frame_to_ascii()
    except AssertionError as ae:
        sys.exit(ae)
"""

def test_manage_args():

    default_args = ["test.gif"]
    gif_name, gif_width, toSkip, toLoop, toReverse,  = manage_args(default_args)

    assert gif_name == "test.gif"
    assert gif_width == 80
    assert toSkip == False
    assert toLoop == False
    assert toReverse == False

    all_args = ["test.gif", "-s", "-l", "-r", "-w", "50"]
    gif_name, gif_width, toSkip, toLoop, toReverse,  = manage_args(all_args)
    assert gif_name == "test.gif"
    assert gif_width == 50
    assert toSkip == True
    assert toLoop == True
    assert toReverse == True

def test_open_gif():

    # to test if file not found
    with pytest.raises(FileNotFoundError): 
        open_gif("filenotfoundtest.gif", 80, False)

    # to test if file was not a GIF
    with pytest.raises(ValueError): 
        open_gif("test.gif.png", 80, False)

    try:
        # to test if everything was correct
        open_gif("test.gif", 80, False)
    except Exception as e:
        pytest.fail(f"Unexpected error: {e}")

def test_frame_to_ascii():

    frames, durations = open_gif("test.gif", 80, False)

    ascii_chars = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", ".", " "]
    ascii_gif = frame_to_ascii(frames, ascii_chars)

    for ascii_frame in ascii_gif:
        for pixel in ascii_frame:
            if pixel != "\n":
                assert pixel in ascii_chars

"""
if __name__=="__main__":
    main()
"""