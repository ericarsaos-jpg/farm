import os  
import shutil 
import plotter as pr
import stage_plotter as sp  # type: ignore
from random import random as rd
from random import choice
import numpy as np
from utils import cust_str
from utils import header_
from utils import welcome_pane, get_raw_ledger, handle_display, my_decode
from functools import partial as P
import time

import matplotlib.pyplot as plt

from ledgers import paths_stats, paths_classics, paths_void,                                                                                                   \
                    paths_GR, paths_phys_obs,                                                                                                                   \
                    paths_grav, paths_rayonnement,                                                                                                               \
                    paths_compact, paths_cosmo, paths_pgal, paths_dgal, paths_astrochimie,                                                                        \
                    paths_hot, paths_iram


#~~~~~~~~~~~~~~~~#
paths = paths_void
#~~~~~~~~~~~~~~~~#

paths, my_questions, number_of_questions, raw_ledger, key_ledgers = get_raw_ledger(paths)

time_scales_str = welcome_pane(number_of_questions, paths)
print(cust_str("\t$p.♦.p$ some help:\t func_list(), var_list(), paths_list()").formating())
print('')

start_time = time.time()
index = 0
stars = []
H = []
hard_H = []
my_hard_questions = []
current_question = None
current_answer = None
current_ref = None

def extract_ledger_root():
    ledger_root = ''
    a_slash_has_passed = False
    for i in range(len(paths[0])):
        if a_slash_has_passed == False:
            ledger_root += paths[0][i]
        if paths[0][i] == '/':
            a_slash_has_passed = True
    return ledger_root    

def get_hard_save_path():
    hard_save_path = extract_ledger_root() + 'hard_save.txt'
    if os.path.isfile(hard_save_path) == False:
        f = open(hard_save_path, "x")
        header_loc = ".\t\t.\t\t.\n.\t\t.\t\t."
        f.write(header_loc)
        f.close()
    return hard_save_path

def hard_save(pos = 0):
    path = get_hard_save_path()
    if len(H)>0+pos:
        with open(path, "a") as f:
            try:
                to_save = '\n' + my_questions[H[-1-pos]][0].decode("utf-8") + '\t\t' + my_questions[H[-1-pos]][1].decode("utf-8") + '\t\t' + my_questions[H[-1-pos]][2].decode("utf-8")
            except UnicodeDecodeError:
                to_save = '\n' + my_questions[H[-1-pos]][0].decode("cp1252") + '\t\t' + my_questions[H[-1-pos]][1].decode("cp1252") + '\t\t' + my_questions[H[-1-pos]][2].decode("cp1252")
            f.write(to_save)
            f.close()
    else:
        print("failed because the history isn't full enough")



def setup_question(entry, index):
    global current_question, current_answer, current_ref
    current_question = cust_str(my_decode(entry[index][0]))
    current_answer = cust_str(my_decode(entry[index][1]))
    current_ref = cust_str(my_decode(entry[index][2]))
    indent = cust_str("\t$u.<==>.u$ ")
    print('')
    handle_display(current_question, indent)

def hard_review(fixed = None):
    global my_hard_questions, current_answer, current_question, current_ref, hard_index
    path = get_hard_save_path()
    print(path)
    try:
        my_hard_questions = np.genfromtxt(path, delimiter = "\t\t", dtype = object, encoding = "utf-8")
    except UnicodeDecodeError:
        my_hard_questions = np.genfromtxt(path, delimiter = "\t\t", dtype = object, encoding = "cp1252")
    number_of_hard_questions = np.shape(my_hard_questions)[0]-2
    if fixed == None:
        hard_index = int(rd()*number_of_hard_questions)+2
    else:
        hard_index = fixed
    setup_question(my_hard_questions, hard_index)
    update_history(1)

def hard_len():
    global my_hard_questions
    path = get_hard_save_path()
    my_hard_questions = np.genfromtxt(path, delimiter = "\t\t", dtype = str)
    number_of_hard_questions = np.shape(my_hard_questions)[0]-2
    print("number of hard question — ", number_of_hard_questions)

def update_history(which_history = None):
    global index, hard_index
    if which_history == None:
        #if current index == last index, we don't update historique
        if len(H) > 0 and index == H[-1]:
            pass
        else:
            H.append(index)
    elif which_history == 1:
        #we update the hard history
        if len(hard_H) > 0 and hard_index == hard_H[-1]:
            pass
        else:
            hard_H.append(hard_index)

def hit_me(fixed = None):
    global current_answer, current_question, current_ref, index
    if fixed == None:
        index = int(rd()*number_of_questions)
    else:
        index = fixed
    setup_question(my_questions, index)
    update_history()

def give_ans(index = None):
    global current_answer, current_question, current_ref

    if len(H)>0 and index == None:
        index = H[-1]
    else:
        index = 0

    indent = cust_str("\t$g.<==>.g$ ")
    indent_ref = cust_str("\t\t\t\t\t\t\t\t\t\t   $r.<==>.r$ ")

    print('')
    handle_display(current_answer, indent)

    print(indent_ref.formating(), end = '')
    print("\033[3m", current_ref.formating(), "::", "idx", index, "\033[23m")
    print('')

def get_time():
    global start_time
    elapsed_time = float(time.time() - start_time)/60.
    print("", f'{elapsed_time : .2f}', " minutes")

def question_done():
    global time_scales_str
    print("", f'{len(H): .0f}', time_scales_str)

def density():
    global start_time
    elapsed_time = int(time.time() - start_time)
    temp = len(H)/elapsed_time*60
    print("questions par minutes\t\t", f'{temp : .1f}')

def my_exit(chatty = True):
    if chatty:
        print(cust_str("\t$r.♦.r$ $i;want to exit instance? (y/n);i$").formating())
        print(cust_str("\t$c.♦.c$ stars :").formating(), stars)
        if_exit = input()
    else:
        if_exit = "y"
    if if_exit == "y":
        if chatty:
            print("")
            print(cust_str("\t$y.♦.y$ duration").formating(), end = "\t\t\t")
            get_time()
            print(cust_str("\t$y.♦.y$ questions done").formating(), end = "\t\t")
            question_done()
            print(cust_str("\t$y.♦.y$ ").formating(), end = "")
            density()
            print("")
        exit()
    else:
        pass

def give_last(position = 0):
    hit_me(H[-1-position])

def save(index_here = None):
    if len(H)>0 and index_here == None:
        stars.append(H[-1])
    elif len(H)>0 and index_here != None:
        stars.append(H[-1 - index_here])
    else:
        stars.append(0)

def review(stars_index = None):
    if stars_index is not None:
        # compresses star_index into a range that's the lenght of stars
        stars_index = min(len(stars)-1, stars_index)
        stars_index = max(-len(stars)+1, stars_index)
    if len(stars) > 0 and stars_index is not None:
        index_here = stars[stars_index]
    elif len(stars) > 0:
        index_here = choice(stars)
    else:
        index_here = 0
    hit_me(index_here)

review_advance = 0
def quick_review():
    global review_advance
    review(review_advance)
    review_advance += 1

def reload_ledgers(tmp_paths, chatty = True):
    global my_questions, number_of_questions, time_scales_str, paths, raw_ledger, key_ledgers
    paths = tmp_paths
    paths, my_questions, number_of_questions, raw_ledger, key_ledgers = get_raw_ledger(paths, my_questions, number_of_questions, raw_ledger, key_ledgers)

    if chatty:
        time_scales_str = welcome_pane(number_of_questions, paths)
        print('')    

def get_raw_pos():
    global index
    pos = index
    k = -1
    for i in range(len(key_ledgers)):
        if pos - key_ledgers[i] < 0:
            break
        else:
            pos -= key_ledgers[i]
            k = i
    return k+1, pos

def inspect():
    ledger, pos = get_raw_pos()
    print(raw_ledger[ledger][pos])

def add_line(sentence, to_prompt = False, to_front = False, no_arrow = False):
    ledger, pos = get_raw_pos()
    if no_arrow == False:
        sentence = str("¨¨$y.==>.y$ " + sentence)
    else:
        sentence = str(sentence)
    sentence = sentence.encode("cp1252")
    if to_prompt == False:
        if to_front == False:
            raw_ledger[ledger][pos][1] += sentence
        else:
            raw_ledger[ledger][pos][1] = sentence + raw_ledger[ledger][pos][1]
    else:
        if to_front == False:
            raw_ledger[ledger][pos][0] += sentence
        else:
            raw_ledger[ledger][pos][0] = sentence + raw_ledger[ledger][pos][0]

def phase_out():
    global index
    add_line("#. ", to_prompt = True, to_front = True, no_arrow = True)
    
    # updates stars so it is still aligned even after removing a questions from the bank
    if len(stars) > 0:
        for i in range(len(stars)):
            if stars[i] > index:
                stars[i] -= 1

    save_that_modif()

def save_that_modif(ledger = None):
    global header_, paths
    if ledger == None:
        ledger, _ = get_raw_pos()
    path = paths[ledger]
    length = len(raw_ledger[ledger])

    # security, we need to duplicate the file before rewriting it
    duplicate_path = path[:-4] # getting rid of ".txt"
    current_time = time.time()
    duplicate_time_sig = format(current_time, '.0f')[5:] # only keeping precision up to seconds plus throwing away info beyong one day
    duplicate_path += "_backup_" + duplicate_time_sig + "_.txt"
    
    shutil.copy2(path, duplicate_path)
    
    with open(path, "w", encoding = "utf-8") as f:
        f.write(header_)
        for i in range(length):
            for k in range(3):
                try:
                    f.write(raw_ledger[ledger][i][k].decode("utf-8"))
                except UnicodeDecodeError:
                    f.write(raw_ledger[ledger][i][k].decode("cp1252"))
                if k != 2:
                    f.write('\t\t')
                else:
                    f.write('\n')  
    f.close()
    print("==> saved successfully")
    print("\t\t\tbck_path:", duplicate_path)
    reload_ledgers(paths, chatty = False)

def test_full_ledger(test_length = 5, sleep_timer = .01, start_position = 0):
    iteration_count = 0
    for i in range(len(my_questions) - start_position):
        slice_ = i + start_position
        hit_me(slice_)
        time.sleep(sleep_timer)
        plt.close('all')
        give_ans(slice_)
        time.sleep(sleep_timer)
        plt.close('all')
        iteration_count += 1
        if iteration_count >= test_length: 
            break

        


# ain't working for now
# def save_all_modif():
#     nb_ledgers = len(paths)
#     print(type(nb_ledgers))
#     # for i in nb_ledgers:
#     #     save_that_modif(i)

# function shortcuts
def hm(fixed = None):
    hit_me(fixed)
def ga(index = None):
    give_ans(index)
def e(chatty = True):
    my_exit(chatty)
def s(index = None):
    save(index)
def rl(paths):
    reload_ledgers(paths)
def gt():
    get_time()
def qd():
    question_done()
def qr():
    quick_review()
def al(sentence, to_prompt = False):
    add_line(sentence, to_prompt = to_prompt)
def stm(ledger = None):
    save_that_modif(ledger)
def gl(position = 0):
    give_last(position)
def cl():
    plt.close('all')

# helping lists
def func_list():
    print("plotter imported as pr\npartial imported as P\n\nhit_me(), hm(), give_ans(), ga(), save(), s(),\ngive_last(), gl(), review(), quick_review(), qr(),\n\ndensity(), get_time(), gt(), question_done(), qd(),\n\nhard_save(), hard_review(), hard_len()\nadd_line('sentence'), al('sentence'), save_that_modif(), stm(),\n\nreload_ledgers(paths_...), rl(paths_...), test_full_ledger(test_length=, sleep_timer=, start_position=),\nmy_exit(), e()")
def var_list():
    print("stars,\nH, hard_H")
def paths_list():
    print("paths_\n\tcompact\n\tGR\n\trayonnement\n\tphys_obs\n\tstats\n\tcosmo\n\tpgal\n\tdgal\n\tastrochimie\n\tgrav")


# print("test colors")
# color_string = "$b.black.b$¤¤$r.red.r$¤¤$g.green.g$¤¤$y.yellow.y$¤¤$u.blue.u$¤¤$p.purple.p$¤¤$c.cyan.c$¤¤$w.white.w$¤¤"
# color_BG = "$B.black.B$¤¤$R.red.R$¤¤$G.green.G$¤¤$Y.yellow.Y$¤¤$U.blue.U$¤¤$P.purple.P$¤¤$C.cyan.C$¤¤$W.white.W$"
# color_string = cust_str(color_string + color_BG).formating()
# print(color_string)