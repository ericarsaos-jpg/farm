import numpy as np
import matplotlib.pyplot as plt
from random import random
from functools import partial as P

G = 6.674*10**-11
c = 2.998*10**8
pi = np.pi
h = 6.626*10**-34
m_e = 9.109*10**-31
m_p = 1.673*10**-27
kB = 1.381*10**-23
M_earth = 5.972*10**24
M_sun = 1.988*10**30

scatter_on = False
grid_on = True
log_plot = 0.0
log_inp = False
y_range = None
number_of_integration = 1

summing_method_for_compute_area_over_dx = None
custom_summation_setting = True

substract_the_constant_term = False


def inp(xi, xf, N):
    global log_inp
    if log_inp:
        return np.logspace(xi, xf, N)
    else:
        return np.linspace(xi, xf, N)
    
# numerical functions that needs plotting

def phi(r, GM, L):
    return -GM/r + L**2 /2 /r**2

    # this is related to the cosmo paper on universe expansion misconceptions
def ph_integrand(R, Ro, OME_M = .3, OME_L = .7):
    omega_M = OME_M*(Ro/R - 1)
    omega_L = OME_L*(Ro**2/R**2 - 1)
    return 1/R * 1/np.sqrt(1 + omega_M + omega_L)



def my_plot(*funcs, param_to_var = None, input_series = None, is_shortcut = False, style = None):
    global grid_on
    global log_plot
    collective_name = []
    entries_in_legend = 0
    plot_kwargs = {}
    plot_kwargs_keys = ["linestyle", "linewidth", "color", "marker"]

    if param_to_var is None and not is_shortcut:
        raise ValueError("param_to_var must be specified")
    if input_series is None:
        input_series = np.linspace(1, 10, 9)
    if style is None:
        style = []
        for f in funcs:
            style.append([None, None, None, None])

    for f, style_ in zip(funcs, style):
        y = f(**{param_to_var: input_series})
        collective_name.append(f.func.__name__)
        name = str(f.func.__name__) +  str(f.keywords)[1:-1]

        for sub_style, key_ in zip(style_, plot_kwargs_keys):
            if sub_style is not None:
                plot_kwargs[key_] = sub_style

        if log_plot == 1.1:
            plt.loglog(input_series, y, label=name, **plot_kwargs)
        elif log_plot == 1.0:
            plt.semilogy(input_series, y, label=name, **plot_kwargs)
        elif log_plot == 0.1:
            plt.semilogx(input_series, y, label=name, **plot_kwargs)
        else:
            log_plot = 0.0
            if scatter_on == False:
                plt.plot(input_series, y, label=name, **plot_kwargs)
            else:
                plt.scatter(input_series, y, label=name)
            if y_range is not None:
                plt.ylim(y_range)
        if name != "":
            entries_in_legend += 1
            

    if grid_on:
        plt.grid()
    if entries_in_legend > 0:
        plt.legend()
    plt.xlabel(param_to_var)
    plt.ylabel(collective_name)
    plt.show()

def plot_primitive(f, u, f_test = None, steps = 10):
    global number_of_integration
    prim = recover_primitive(f, u, steps)
    for _ in range(int(number_of_integration)-1):    
        prim = recover_primitive(prim, u, steps)

    if f_test == None:
        specific_style = [[None, 1], [None, 1]]
        my_plot(P(f), P(prim), param_to_var ="t", input_series = u, style = specific_style)
    else:
        specific_style = [[None, 1], [None, 1], [(25, (5, 10)), .8, 'k']]
        my_plot(P(f), P(prim), P(f_test), param_to_var ="t", input_series = u, style = specific_style)

def recover_primitive(f, t, steps = 10):
    y = np.zeros(len(t))
    x_i = t[0]
    for i in range(len(t)):
        x_f = t[i]
        y[i] = area_over_range(f, x_i, x_f, i, steps)
    def PRIMIT(t):
        return y
    return PRIMIT

def area_over_range(f, x_i, x_f, k, steps = 10):
    global summing_method_for_compute_area_over_dx, custom_summation_setting, substract_the_constant_term
    steps = int(steps*(8.5/10 + random()*3/10))     # this helps to avoid artifacts caused by 'nice' ratio of range/step
    summation = 0

    try:
        f(0)
        non_divergent = True
    except:
        non_divergent = False

    if non_divergent and type(f(0)) == np.ndarray:
        constant_term = np.floor(np.average(f(0))*100)/100 * substract_the_constant_term # we say that values under a percent can only be noise
        dx = 2*(x_f-x_i)/(k+1)
        for i in range(int(k/2)):
            y_i = f(0)[2*i] -constant_term
            y_mid = f(0)[2*i + 1] -constant_term
            y_f = f(0)[2*i + 2] -constant_term

            if summing_method_for_compute_area_over_dx is None: 
                summing_method_for_compute_area_over_dx = "triangle"
                custom_summation_setting = False
            summation += compute_area_over_dx(dx, y_i, y_mid, y_f)            
            if not custom_summation_setting: 
                summing_method_for_compute_area_over_dx = None
                custom_summation_setting = True
    else:
        dx = (x_f-x_i)/steps
        x_range = np.linspace(x_i, x_f, 2*steps+1)
        for i in range(steps):
            y_i = f(x_range[2*i])
            y_mid = f(x_range[2*i + 1])
            y_f = f(x_range[2*i + 2])

            if summing_method_for_compute_area_over_dx is None: 
                summing_method_for_compute_area_over_dx = "quadratic"
                custom_summation_setting = False
            summation += compute_area_over_dx(dx, y_i, y_mid, y_f)
            if not custom_summation_setting: 
                summing_method_for_compute_area_over_dx = None
                custom_summation_setting = True

    return summation

def compute_area_over_dx(dx, y_i, y_mid, y_f):
    global summing_method_for_compute_area_over_dx
    if summing_method_for_compute_area_over_dx == "quadratic":
        mid = (y_i + y_f)/2
        a1 = dx*mid
        a2 = dx*(2/3)*(y_mid - mid)
        area = a1 + a2
    elif summing_method_for_compute_area_over_dx == "triangle":
        a1 = dx*(y_i + y_mid)/4
        a2 = dx*(y_mid + y_f)/4
        area = a1 + a2
    elif summing_method_for_compute_area_over_dx == "rectangle":
        area = dx*y_i/2 + dx*y_mid/2
    else:
        area = 0
    return area

# function shortcuts
def mp(*funcs, ptv = None, i = None, is_shortcut = True, style = None):
    if ptv is None:
        raise ValueError("ptv must be specified")
    my_plot(*funcs, param_to_var = ptv, input_series = i, is_shortcut = is_shortcut, style = style)


# helping lists
def func_list():
    print("how_to_use(), what(partial_func),\ninp(xi=, xf=, N=), phi(r, GM, L), ph_integrand(R, Ro, OME_M=.3, OME_L=.7),\n\nmy_plot(*funcs, param_to_var=, input_series=), mp(*funcs, ptv=, i=)")

def var_list():
    print("G,\nc, pi, h, m_e, m_p\ngrid_on")

def what(partial_func):
    print("function name: \t\t", partial_func.func.__name__)
    print("parameters: \t\t", partial_func.keywords)

def how_to_use():
    print('''  
    ==> define any mathematical function, ex:
          
def f1(u, a, b):
    return a*u + b
          
    ==> then define vector x to plot the function(s) thanks to my_plot:

my_plot(P(f1, a = 1, b = 1), param_to_var = "u", input_series = x)
          
    ==> if a has to vary then:
          
my_plot(P(f1, u = 1, b = 1), param_to_var = "a", input_series = x)
''')