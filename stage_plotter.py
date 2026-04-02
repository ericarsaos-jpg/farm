import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import random
from PIL import Image
from scipy.ndimage import rotate

global size_mat
global random_threshold
global title_fontsize
global axis_ticks_fontsize
title_fontsize = 7
axis_ticks_fontsize = 5
size_mat = 200
random_threshold = 0.1
n_repeats = 100

incremental_angle_added = 1

img_path = r"satge_lux/NGC5584.png"

global mask
mask = None


def uv_plane_sandbox(input_img = None):
    global size_mat
    global random_threshold
    global mask
    original_image = np.zeros((size_mat, size_mat))

    if input_img is not None:
        extracted_image = Image.open(img_path).convert('L')
        extracted_image = extracted_image.resize((size_mat, size_mat), Image.Resampling.LANCZOS)
        original_image = np.array(extracted_image)
    else:
        original_image = produce_random_mask(1, size_mat, random_threshold)

    plt.figure(figsize=(7, 7))

    plt.subplot(3, 2, 1)
    print_matrix(original_image, title = f"Original Matrix, size: {size_mat}x{size_mat}")

    plt.subplot(3, 2, 2)
    original_image_fft = np.fft.fftshift(np.abs(np.fft.fft2(original_image)))
    print_matrix(np.log(original_image_fft + 1), title = "FFT of the Matrix")

    plt.subplot(3, 2, 4)
    mask = produce_random_mask(n_repeats, size_mat, random_threshold)
    print_matrix(mask[0], title = f"first random mask, proportion: {random_threshold}")

    difference = np.zeros((n_repeats, size_mat, size_mat))
    difference_fft = np.zeros((n_repeats, size_mat, size_mat))

    for i in range(n_repeats):
        difference[i] = original_image_fft * mask[i]
        difference_fft[i] = np.fft.fftshift(np.abs(np.fft.fft2(difference[i])))

    plt.subplot(3, 2, 6)
    print_matrix(difference[0], title = "Difference for first random mask")

    plt.subplot(3, 2, 5)
    print_matrix(np.log(difference_fft[0] + 1), title = "FFT of the Difference for first random mask")

    plt.subplot(3, 2, 3)
    ##
    # average_difference_fft = np.sum(difference_fft, axis=0) / n_repeats
    # print_matrix(np.log(average_difference_fft + 1), title = f"Average of the FFT of the Differences, rep: {n_repeats}, incr angle: {incremental_angle_added}")
    ##
    average_difference = np.sum(difference, axis=0) / n_repeats
    fft_average_difference = np.fft.fftshift(np.abs(np.fft.fft2(average_difference)))
    print_matrix(np.log(fft_average_difference + 1), title = f"FFT of the Average of the Differences, rep: {n_repeats}, incr angle: {incremental_angle_added}")


def produce_random_mask(n = n_repeats, size = size_mat, threshold = random_threshold):
    mask = np.zeros((n, size, size))
    half_size = size // 2
    for i in range(size):
        for j in range(size):
            point_modulus = np.sqrt((i - half_size) ** 2 + (j - half_size) ** 2)
            if point_modulus < half_size*.1 and random.random() < threshold:
                mask[0, i, j] = 1
            elif point_modulus < half_size*.2 and random.random() < threshold*.1:
                mask[0, i, j] = 1
            elif point_modulus < half_size*.7 and random.random() < threshold*.01:
                mask[0, i, j] = 1
        
    for i in range(n-1):
        angle_added = incremental_angle_added*(i+1)
        mask[i+1] = rotate(mask[0], angle=angle_added, reshape=False, order=0)
    return mask

def print_mask_array(columns_ = 3):
    global mask
    mask_ = mask
    slots = min(mask_.shape[0], columns_**2)
    plt.figure(figsize=(7, 7))
    for i in range(slots):
        plt.subplot(slots // columns_ + 1, columns_, i + 1)
        plt.imshow(mask_[i], cmap='gray')
        plt.axis('off')
        plt.tight_layout(pad = .05)
    fix_plt_position(1000, 25)
    plt.show(block = False)





def fix_plt_position(up_left_x, up_left_y, delta = 0.05):
    manager = plt.get_current_fig_manager()
    manager.window.wm_geometry(f"+{up_left_x}+{up_left_y}")
    plt.subplots_adjust(        
        left = delta,
        bottom = delta,
        right = 1 - delta,
        top = 1 - delta,        
    )

def print_matrix(mat, title = "Matrix"):
    plt.imshow(mat, cmap='gray')
    plt.xticks(fontsize=axis_ticks_fontsize)
    plt.yticks(fontsize=axis_ticks_fontsize)
    plt.title(title, fontsize=title_fontsize)
    fix_plt_position(1000, 25)
    plt.show(block = False)


def q():
    plt.close()

def e():
    import sys
    sys.exit()


## help

def global_var_list():
    print("size_mat")
    print("random_threshold")
    print("n_repeats")