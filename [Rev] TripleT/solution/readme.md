### Flag

CTF{TXT_TO_TXT_THRU_PIC}

### Methodology

The idea here is to convert a PNG into a TXT file through a given script. The flag is hidden in the original image, so finding it becomes a task of reverse-engineering the script used to convert the image to text. This script is provided in the problem as [i2t.py](../problem/i2t.py).

The method used here is as follows: imagine the whole image as a grid of Red, Green, or Blue pixels.

For every three rows (take rows 1, 2, and 3 as an example), and for a FIXED column, note the values of the pixels in each of these rows in order (it could be RRR, GRB, BGB, GGR, etc). You’ll notice that 27 such combinations are possible.

We define our character set as every letter from 'a' to 'z' with '-' as the 27th character. We can now assign one unique character to each combination of three pixel values in the image.

Using this system, we can convert the whole PNG into a TXT file (given that the height of the image is a multiple of 3).

### Script

[t2i.py](../solution/t2i.py) is the solver script for the problem, and the [output image](../solution/output.png) is linked here as well.

Usage:
`python t2i.py "text-here" output.png`

The script simply reverses the process by taking each letter, converting it back into its corresponding pixel combination, and then constructing the image using those combinations.

### Notes

This method works best for images that are made using just 3 tones, for a larger number of tones a much larger character set would be needed.