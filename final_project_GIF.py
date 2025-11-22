
import imageio.v3 as iio
filenames = [ 
    r"D:\Learnings\img1.png",
    r"D:\Learnings\img2.png",
    r"D:\Learnings\img3.png"
    ]
images = [ ]

##To go through the file paths and read the images using imageio library’s .imread() method:
for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('misal_pav.gif', images, duration = 500, loop = 0)

from PIL import Image

gif = Image.open("misal_pav.gif")
gif.show()
