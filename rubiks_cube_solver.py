from random import randint
import tkinter as tk
import copy, webbrowser, os
from tkinter import *

# globals
moves_list = []
last_scramble = []
f2l_list = []
step_moves_list = []
solution_length = 0

# Creates a 3D list representing a solved cube
def make_cube():
    global step_moves_list, f2l_list, moves_list
    step_moves_list = [0,0,0,0]
    f2l_list = []
    moves_list = []
    return [   [['W', 'W', 'W'],
                ['W', 'W', 'W'],
                ['W', 'W', 'W']], # Up/white [0]
               
               [['G', 'G', 'G'],
                ['G', 'G', 'G'],
                ['G', 'G', 'G']], # Front/green [1]
               
               [['R', 'R', 'R'],
                ['R', 'R', 'R'],
                ['R', 'R', 'R']], # Right/red [2]
               
               [['O', 'O', 'O'],
                ['O', 'O', 'O'],
                ['O', 'O', 'O']], # Left/orange [3]
               
               [['Y', 'Y', 'Y'],
                ['Y', 'Y', 'Y'],
                ['Y', 'Y', 'Y']], # Down/yellow [4]
               
               [['B', 'B', 'B'],
                ['B', 'B', 'B'],
                ['B', 'B', 'B']]] # Back/blue [5]

a = make_cube()

# Prints a string representation of the cube to the interpreter
def print_cube():
    print('\t\t'+str(a[5][0])+'\n\t\t'+str(a[5][1])+'\n\t\t'+str(a[5][2]))   
    print(str(a[3][0])+' '+str(a[0][0])+' '+str(a[2][0]))
    print(str(a[3][1])+' '+str(a[0][1])+' '+str(a[2][1]))   
    print(str(a[3][2])+' '+str(a[0][2])+' '+str(a[2][2]))
    print('\t\t'+str(a[1][0])+'\n\t\t'+str(a[1][1])+'\n\t\t'+str(a[1][2]))
    print('\t\t'+str(a[4][0])+'\n\t\t'+str(a[4][1])+'\n\t\t'+str(a[4][2]))

# Simplifies the list of moves and returns a string representation of the moves
def get_moves():
    simplify_moves()
    s = ""
    for i in moves_list:
        s += str(i) + " "
    s = str.replace(s, "i", "'")[:-1] 
    return s

# Returns a string representation of the last scramble
def get_scramble():
    s = ""
    for i in last_scramble:
        s += str(i) + " "
    s = str.replace(s, "i", "'")[:-1]
    return s

# Helper function: returns True if all elements in a set are equal
def all_same(items):
    return all(x == items[0] for x in items)

# Transforms a given move into the corresponding move after a Y-rotation
def yTransform(move):
    if move[0] in ["U", "D"]:
        return move
    if move[0] == "F":
        return "R" + move[1:]
    if move[0] == "R":
        return "B" + move[1:]
    if move[0] == "B":
        return "L" + move[1:]
    if move[0] == "L":
        return "F" + move[1:]
    raise Exception("Invalid move to yTransform: " + move)

# Modifies the global moves list by removing redundancies (e.g., U U U -> Ui)
def simplify_moves():
    global moves_list, solution_length
    new_list = []
    prev_move = ""
    yCount = 0
    for move in moves_list:
        if move == "Y":
            yCount += 1
            yCount %= 4
            continue
        if move == "Yi":
            yCount += 3
            yCount %= 4
            continue
        if move == "Y2":
            yCount += 2
            yCount %= 4
            continue
        if yCount > 0:
            for i in range(yCount):
                move = yTransform(move)
        if prev_move == "" or prev_move == '':
            prev_move = move
            new_list.append(move)
            continue
        if move[0] == prev_move[0]:
            if len(move) == 1:
                if len(prev_move) <= 1:
                    del new_list[-1]
                    mv = move[0] + "2"
                    new_list.append(mv)
                    prev_move = mv
                    continue
                if prev_move[1] == "i":
                    del new_list[-1]
                    prev_move = new_list[-1] if len(new_list) > 0 else ""
                    continue
                if prev_move[1] == "2":
                    del new_list[-1]
                    mv = move[0] + "i"
                    new_list.append(mv)
                    prev_move = mv
                    continue
            if move[1] == "i":
                if len(prev_move) == 1:
                    del new_list[-1]
                    prev_move = new_list[-1] if len(new_list) > 0 else ""
                    continue
                if prev_move[1] == "i":
                    del new_list[-1]
                    mv = move[0] + "2"
                    new_list.append(mv)
                    prev_move = mv
                    continue
                if prev_move[1] == "2":
                    del new_list[-1]
                    mv = move[0]
                    new_list.append(mv)
                    prev_move = mv
                    continue
            if move[1] == "2":
                if len(prev_move) == 1:
                    del new_list[-1]
                    mv = move[0] + "i"
                    new_list.append(mv)
                    prev_move = mv
                    continue
                if prev_move[1] == "i":
                    del new_list[-1]
                    mv = move[0]
                    new_list.append(mv)
                    prev_move = mv
                    continue
                if prev_move[1] == "2":
                    del new_list[-1]
                    prev_move = new_list[-1] if len(new_list) > 0 else ""
                    continue
        new_list.append(move)
        prev_move = move
    solution_length = len(new_list)
    moves_list = new_list

# Sets up the cube to perform a move by rotating that face to the top
def setup(face):
    face = str.lower(face)
    if face == "f":
        move("X")
    elif face == "r":
        move("Zi")
    elif face == "l":
        move("Z")
    elif face == "d":
        move("X2")
    elif face == "b":
        move("Xi")
    else:
        raise Exception("Invalid setup; face: " + face)

# Performs the inverse of setup to restore the cube's previous orientation
def undo(face):
    face = str.lower(face)
    if face == "f":
        move("Xi")
    elif face == "r":
        move("Z")
    elif face == "l":
        move("Zi")
    elif face == "d":
        move("X2")
    elif face == "b":
        move("X")
    else:
        raise Exception("Invalid undo; face: " + face)

# Tokenizes a string of moves and applies them
def m(s):
    s = str.replace(s, "'", "i")
    k = s.split(' ')
    global moves_list, solution_length
    solution_length += len(k)
    for word in k:
        moves_list.append(word)
        move(word)

# Performs a move by setting up, performing U moves, and undoing the setup
def move(mv):
    mv = str.lower(mv)
    if mv == "u":
        U()
    elif mv == "u2":
        move("U"); move("U");
    elif mv == "ui":
        move("U"); move("U"); move("U");
    elif mv == "f":
        setup("F"); U(); undo("F");
    elif mv == "f2":
        move("F"); move("F");
    elif mv == "fi":
        move("F"); move("F"); move("F");
    elif mv == "r":
        setup("R"); U(); undo("R");
    elif mv == "r2":
        move("R"); move("R");
    elif mv == "ri":
        move("R"); move("R"); move("R");
    elif mv == "l":
        setup("L"); U(); undo("L");
    elif mv == "l2":
        move("L"); move("L");
    elif mv == "li":
        move("L"); move("L"); move("L");
    elif mv == "b":
        setup("B"); U(); undo("B");
    elif mv == "b2":
        move("B"); move("B");
    elif mv == "bi":
        move("B"); move("B"); move("B");
    elif mv == "d":
        setup("D"); U(); undo("D");
    elif mv == "d2":
        move("D"); move("D");
    elif mv == "di":
        move("D"); move("D"); move("D");
    elif mv == "x":
        rotate("X")
    elif mv == "x2":
        move("X"); move("X");
    elif mv == "xi":
        move("X"); move("X"); move("X");
    elif mv == "y":
        rotate("Y")
    elif mv == "y2":
        move("Y"); move("Y");
    elif mv == "yi":
        move("Y"); move("Y"); move("Y");
    elif mv == "z":
        rotate("Z")
    elif mv == "z2":
        move("Z"); move("Z");
    elif mv == "zi":
        move("Z"); move("Z"); move("Z");
    elif mv == "uw":
        move("D"); move("Y");
    elif mv == "uw2":
        move("UW"); move("UW");
    elif mv == "uwi":
        move("UW"); move("UW"); move("UW");
    elif mv == "m":
        move("Li"); move("R"); move("Xi");
    elif mv == "mi":
        move("M"); move("M"); move("M");
    elif mv == "m2":
        move("M"); move("M");
    elif mv == "rw":
        move("L"); move("X");
    elif mv == "rwi":
        move("RW"); move("RW"); move("RW");
    elif mv == "rw2":
        move("RW"); move("RW");
    elif mv == "fw":
        move("Bi"); move("Z");
    elif mv == "fwi":
        move("FW"); move("FW"); move("FW");
    elif mv == "fw2":
        move("FW"); move("FW");
    elif mv == "lw":
        move("R"); move("Xi");
    elif mv == "lwi":
        move("LW"); move("LW"); move("LW");
    elif mv == "lw2":
        move("LW"); move("LW");
    elif mv == "bw":
        move("F"); move("Zi");
    elif mv == "bwi":
        move("BW"); move("BW"); move("BW");
    elif mv == "bw2":
        move("BW"); move("BW");
    elif mv == "dw":
        move("U"); move("Yi");
    elif mv == "dwi":
        move("DW"); move("DW"); move("DW");
    elif mv == "dw2":
        move("DW"); move("DW");
    else:
        raise Exception("Invalid Move: " + str(mv))

# Rotates the entire cube along a particular axis
def rotate(axis):
    axis = str.lower(axis)
    if axis == 'x': # R rotation
        temp = a[0]
        a[0] = a[1]
        a[1] = a[4]
        a[4] = a[5]
        a[5] = temp
        rotate_face_counterclockwise("L")
        rotate_face_clockwise("R")
    elif axis == 'y': # U rotation
        temp = a[1]
        a[1] = a[2]
        a[2] = a[5]
        a[5] = a[3]
        a[3] = temp
        rotate_face_clockwise("L")
        rotate_face_clockwise("F")
        rotate_face_clockwise("R")
        rotate_face_clockwise("B")
        rotate_face_clockwise("U")
        rotate_face_counterclockwise("D")
    elif axis == 'z': # F rotation
        temp = a[0]
        a[0] = a[3]
        a[3] = a[4]
        a[4] = a[2]
        a[2] = temp
        rotate_face_clockwise("L"); rotate_face_clockwise("L");
        rotate_face_clockwise("D"); rotate_face_clockwise("D");
        rotate_face_clockwise("F")
        rotate_face_counterclockwise("B")
    else:
        raise Exception("Invalid rotation: " + axis)

# Performs a U move (clockwise rotation of the Up face)
def U():
    # Rotate U face
    temp = a[0][0][0]
    a[0][0][0] = a[0][2][0]
    a[0][2][0] = a[0][2][2]
    a[0][2][2] = a[0][0][2]
    a[0][0][2] = temp
    temp = a[0][0][1]
    a[0][0][1] = a[0][1][0]
    a[0][1][0] = a[0][2][1]
    a[0][2][1] = a[0][1][2]
    a[0][1][2] = temp

    # Rotate adjacent faces
    temp = a[5][2][0]
    a[5][2][0] = a[3][2][2]
    a[3][2][2] = a[1][0][2]
    a[1][0][2] = a[2][0][0]
    a[2][0][0] = temp
    temp = a[5][2][1]
    a[5][2][1] = a[3][1][2]
    a[3][1][2] = a[1][0][1]
    a[1][0][1] = a[2][1][0]
    a[2][1][0] = temp
    temp = a[5][2][2]
    a[5][2][2] = a[3][0][2]
    a[3][0][2] = a[1][0][0]
    a[1][0][0] = a[2][2][0]
    a[2][2][0] = temp

# Rotates a particular face counter-clockwise
def rotate_face_counterclockwise(face):
    rotate_face_clockwise(face)
    rotate_face_clockwise(face)
    rotate_face_clockwise(face)

# Rotates a particular face clockwise
def rotate_face_clockwise(face):
    f_id = -1
    face = str.lower(face)
    if face == "u":
        f_id = 0
    elif face == "f":
        f_id = 1
    elif face == "r":
        f_id = 2
    elif face == "l":
        f_id = 3
    elif face == "d":
        f_id = 4
    elif face == "b":
        f_id = 5
    else:
        raise Exception("Invalid face: " + face)
    temp = a[f_id][0][0]
    a[f_id][0][0] = a[f_id][2][0]
    a[f_id][2][0] = a[f_id][2][2]
    a[f_id][2][2] = a[f_id][0][2]
    a[f_id][0][2] = temp
    temp = a[f_id][0][1]
    a[f_id][0][1] = a[f_id][1][0]
    a[f_id][1][0] = a[f_id][2][1]
    a[f_id][2][1] = a[f_id][1][2]
    a[f_id][1][2] = temp

# Randomly scrambles the cube given a number of moves, or given a list of moves
def scramble(moves=25):
    global last_scramble, moves_list, solution_length, a
    a = make_cube()
    if hasattr(moves, '__iter__'): # Scramble given a list of moves
        m(moves)
        moves_list = []
        solution_length = 0
        temp = moves.split(' ')
        last_scramble = temp
    else: # Scramble randomly a certain number of times
        moves_list = [] # Reset moves_list
        last_scramble = [] # Reset last scramble
        prevMove = ""
        for i in range(moves):
            while True:
                thisMove = ""
                r = randint(0, 5)
                if r == 0:
                    thisMove += "U"
                elif r == 1:
                    thisMove += "F"
                elif r == 2:
                    thisMove += "R"
                elif r == 3:
                    thisMove += "L"
                elif r == 4:
                    thisMove += "D"
                elif r == 5:
                    thisMove += "B"
                # Ensure consecutive moves are not on opposite faces
                if thisMove == "U" and prevMove != "U" and prevMove != "D":
                    break
                if thisMove == "F" and prevMove != "F" and prevMove != "B":
                    break
                if thisMove == "R" and prevMove != "R" and prevMove != "L":
                    break
                if thisMove == "L" and prevMove != "L" and prevMove != "R":
                    break
                if thisMove == "D" and prevMove != "D" and prevMove != "U":
                    break
                if thisMove == "B" and prevMove != "B" and prevMove != "F":
                    break
            r = randint(0, 3)
            if r == 1:
                move(thisMove + "i")
                last_scramble.append(thisMove + "i")
            elif r == 2:
                move(thisMove + "2")
                last_scramble.append(thisMove + "2")
            else:
                move(thisMove)
                last_scramble.append(thisMove)
            prevMove = thisMove
    
# Solves the top cross as part of the OLL step
def topCross():
    # If all the edges are already white, cross is done
    if a[0][0][1] == a[0][1][0] == a[0][1][2] == a[0][2][1]:
        return
    else:
        while a[0][0][1] != "W" or a[0][1][0] != "W" or a[0][1][2] != "W" or a[0][2][1] != "W":
            if a[0][1][0] == a[0][1][2]: # Horizontal line case
                    m("F R U Ri Ui Fi")
                    break
            elif a[0][0][1] == a[0][2][1]: # Vertical line case
                    m("U F R U Ri Ui Fi")
                    break
            elif a[0][0][1] != "W" and a[0][1][0] != "W" and a[0][1][2] != "W" and a[0][2][1] != "W": # Dot case
                    m("F U R Ui Ri Fi U F R U Ri Ui Fi")
                    break
            elif a[0][1][2] == a[0][2][1] or a[0][0][1] == a[0][1][0]: # L-shape case
                    m("F R U Ri Ui Fi")
            else: # Rotate U face to find a solvable pattern
                    m("U")
                    
# Returns True if the top face is solved
def isTopSolved():
    return a[0][0][0] == a[0][0][1] == a[0][0][2] == a[0][1][0] == a[0][1][1] == a[0][1][2] == a[0][2][0] == a[0][2][1] == a[0][2][2]			

# Puts a single edge piece in the proper location for the cross
# Assumes the cross is formed on the bottom (yellow face)
def putCrossEdge():
    global moves_list
    for i in range(3):
        if i == 1:
            m("Ri U R F2")  # Bring out back-right edge
        elif i == 2:
            m("L Ui Li F2") # Bring out back-left edge
        for j in range(4):
            for k in range(4):
                if "Y" in [a[4][0][1], a[1][2][1]]: # Check if edge is in correct D-layer position
                    return
                m("F") # Rotate F face to bring edge to D layer
            m("U") # Rotate U face to align edge

# Performs the first step of the solution: the cross (on the yellow face)
def cross():
    for i in range(4):
        putCrossEdge()
        assert "Y" in [a[4][0][1], a[1][2][1]] # Assert edge is in D layer
        if a[1][2][1] == "Y": # Orient if necessary
            m("Fi R U Ri F2")
        m("Di") # Rotate D face to move to next slot

    # Permute to correct face: move down face until 2 are lined up,
    # then swap the other 2 if they need to be swapped
    condition = False
    while not condition:
        fSame = a[1][1][1] == a[1][2][1]
        rSame = a[2][1][1] == a[2][1][2]
        bSame = a[5][1][1] == a[5][0][1]
        lSame = a[3][1][1] == a[3][1][0]
        condition = (fSame, rSame, bSame, lSame).count(True) >= 2
        if not condition:
            m("D")
    if (fSame, rSame, bSame, lSame).count(True) == 4: # All aligned
        return
    assert (fSame, rSame, bSame, lSame).count(True) == 2 # Should have exactly 2 aligned
    if not fSame and not bSame:
        m("F2 U2 B2 U2 F2") # Swap front-back
    elif not rSame and not lSame:
        m("R2 U2 L2 U2 R2") # Swap right-left
    elif not fSame and not rSame:
        m("F2 Ui R2 U F2") # Swap front-right
    elif not rSame and not bSame:
        m("R2 Ui B2 U R2") # Swap right-back
    elif not bSame and not lSame:
        m("B2 Ui L2 U B2") # Swap back-left
    elif not lSame and not fSame:
        m("L2 Ui F2 U L2") # Swap left-front
    # Re-check alignment after swaps
    fSame = a[1][1][1] == a[1][2][1]
    rSame = a[2][1][1] == a[2][1][2]
    bSame = a[5][1][1] == a[5][0][1]
    lSame = a[3][1][1] == a[3][1][0]
    assert all([fSame, rSame, bSame, lSame]) # All should be aligned now

# Solves the front-right F2L slot using various algorithms
def solveFrontSlot():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    dmid = a[4][1][1]
    # Corner orientations if in U layer (first letter indicates facing color)
    fCorU = a[1][0][2] == dmid and a[0][2][2] == fmid and a[2][2][0] == rmid
    rCorU = a[2][2][0] == dmid and a[1][0][2] == fmid and a[0][2][2] == rmid
    uCorU = a[0][2][2] == dmid and a[2][2][0] == fmid and a[1][0][2] == rmid
    # Corner orientations for correct location in D layer
    fCorD = a[1][2][2] == dmid and a[2][2][2] == fmid and a[4][0][2] == rmid
    rCorD = a[2][2][2] == dmid and a[4][0][2] == fmid and a[1][2][2] == rmid
    dCorD = a[4][0][2] == dmid and a[1][2][2] == fmid and a[2][2][2] == rmid # Solved spot
    # Edge orientations on U layer (normal or flipped based on F face)
    norEdgeFU = a[1][0][1] == fmid and a[0][2][1] == rmid
    norEdgeLU = a[3][1][2] == fmid and a[0][1][0] == rmid
    norEdgeBU = a[5][2][1] == fmid and a[0][0][1] == rmid
    norEdgeRU = a[2][1][0] == fmid and a[0][1][2] == rmid
    norEdgeAny = norEdgeFU or norEdgeLU or norEdgeBU or norEdgeRU
    flipEdgeFU = a[0][2][1] == fmid and a[1][0][1] == rmid
    flipEdgeLU = a[0][1][0] == fmid and a[3][1][2] == rmid
    flipEdgeBU = a[0][0][1] == fmid and a[5][2][1] == rmid
    flipEdgeRU = a[0][1][2] == fmid and a[2][1][0] == rmid
    flipEdgeAny = flipEdgeFU or flipEdgeLU or flipEdgeBU or flipEdgeRU
    # Edge orientations for normal or flipped insertion into slot
    norEdgeInsert = a[1][1][2] == fmid and a[2][2][1] == rmid # Solved spot
    flipEdgeInsert = a[2][2][1] == fmid and a[1][1][2] == rmid
    # Check if back-right or front-left slots are open (for lookahead)
    backRight = a[4][2][2] == dmid and a[5][1][2] == a[5][0][2] == a[5][1][1] and a[2][0][1] == a[2][0][2] == rmid
    frontLeft = a[4][0][0] == dmid and a[1][1][0] == a[1][2][0] == fmid and a[3][2][0] == a[3][2][1] == a[3][1][1]
    
    if dCorD and norEdgeInsert: 
        return
    # Easy Cases
    elif fCorU and flipEdgeRU: # Case 1
        m("U R Ui Ri")
    elif rCorU and norEdgeFU: # Case 2
        m("F Ri Fi R")
    elif fCorU and norEdgeLU: # Case 3
        m("Fi Ui F")
    elif rCorU and flipEdgeBU: # Case 4
        m("R U Ri")
    # Reposition Edge
    elif fCorU and flipEdgeBU: # Case 5
        m("F2 Li Ui L U F2")
    elif rCorU and norEdgeLU: # Case 6
        m("R2 B U Bi Ui R2")
    elif fCorU and flipEdgeLU: # Case 7
        m("Ui R U2 Ri U2 R Ui Ri")
    elif rCorU and norEdgeBU: # Case 8
        m("U Fi U2 F Ui F Ri Fi R")
    # Reposition edge and Corner Flip
    elif fCorU and norEdgeBU: # Case 9
        m("Ui R Ui Ri U Fi Ui F")
    elif rCorU and flipEdgeLU: # Case 10
        if not backRight:
            m("Ri U R2 U Ri")
        else:
            m("Ui R U Ri U R U Ri")
    elif fCorU and norEdgeRU: # Case 11
        m("Ui R U2 Ri U Fi Ui F")
    elif rCorU and flipEdgeFU: # Case 12
        if not backRight:
            m("Ri U2 R2 U Ri")
        else:
            m("Ri U2 R2 U R2 U R")
    elif fCorU and norEdgeFU: # Case 13
        if not backRight:
            m("Ri U R Fi Ui F")
        else:
            m("U Fi U F Ui Fi Ui F")
    elif rCorU and flipEdgeRU: # Case 14
        m("Ui R Ui Ri U R U Ri")
    # Split Pair by Going Over
    elif fCorU and flipEdgeFU: # Case 15
        if not backRight:
            m("Ui Ri U R Ui R U Ri")
        elif not frontLeft:
            m("U R Ui Ri D R Ui Ri Di")
        else:
            m("U Ri F R Fi U R U Ri")
    elif rCorU and norEdgeRU: # Case 16
        m("R Ui Ri U2 Fi Ui F")
    elif uCorU and flipEdgeRU: # Case 17
        m("R U2 Ri Ui R U Ri")
    elif uCorU and norEdgeFU: # Case 18
        m("Fi U2 F U Fi Ui F")
    # Pair made on side
    elif uCorU and flipEdgeBU: # Case 19
        m("U R U2 R2 F R Fi")
    elif uCorU and norEdgeLU: # Case 20
        m("Ui Fi U2 F2 Ri Fi R")
    elif uCorU and flipEdgeLU: # Case 21
        m("R B U2 Bi Ri")
    elif uCorU and norEdgeBU: # Case 22
        m("Fi Li U2 L F")
    # Weird Cases
    elif uCorU and flipEdgeFU: # Case 23
        m("U2 R2 U2 Ri Ui R Ui R2")
    elif uCorU and norEdgeRU: # Case 24
        m("U Fi Li U L F R U Ri")
    # Corner in Place, edge in the U face (All these cases also have set-up moves)
    elif dCorD and flipEdgeAny: # Case 25
        if flipEdgeBU:
            m("U") # Set-up move
        elif flipEdgeLU:
            m("U2") # Set-up move
        elif flipEdgeFU:
            m("Ui") # Set-up move
        if not backRight:
            m("R2 Ui Ri U R2")
        else:
            m("Ri Fi R U R Ui Ri F")
    elif dCorD and norEdgeAny: # Case 26
        if norEdgeRU:
            m("U") # Set-up move
        elif norEdgeBU:
            m("U2") # Set-up move
        elif norEdgeLU:
            m("Ui") # Set-up move
        m("U R Ui Ri F Ri Fi R")
    elif fCorD and flipEdgeAny: # Case 27
        if flipEdgeBU:
            m("U") # Set-up move
        elif flipEdgeLU:
            m("U2") # Set-up move
        elif flipEdgeFU:
            m("Ui") # Set-up move
        m("R Ui Ri U R Ui Ri")
    elif rCorD and norEdgeAny: # Case 28
        if norEdgeRU:
            m("U") # Set-up move
        elif norEdgeBU:
            m("U2") # Set-up move
        elif norEdgeLU:
            m("Ui") # Set-up move
        m("R U Ri Ui F Ri Fi R")
    elif fCorD and norEdgeAny: # Case 29
        if norEdgeRU:
            m("U") # Set-up move
        elif norEdgeBU:
            m("U2") # Set-up move
        elif norEdgeLU:
            m("Ui") # Set-up move
        m("U2 R Ui Ri Fi Ui F")
    elif rCorD and flipEdgeAny: # Case 30
        if flipEdgeBU:
            m("U") # Set-up move
        elif flipEdgeLU:
            m("U2") # Set-up move
        elif flipEdgeFU:
            m("Ui") # Set-up move
        m("R U Ri Ui R U Ri")
    # Edge in place, corner in U Face
    elif uCorU and flipEdgeInsert: # Case 31
        m("R U2 Ri Ui F Ri Fi R")
    elif uCorU and norEdgeInsert: # Case 32
        m("R2 U R2 U R2 U2 R2")
    elif fCorU and norEdgeInsert: # Case 33
        m("Ui R Ui Ri U2 R Ui Ri")
    elif rCorU and norEdgeInsert: # Case 34
        m("Ui R U2 Ri U R U Ri")
    elif fCorU and flipEdgeInsert: # Case 35
        m("U2 R Ui Ri Ui Fi Ui F")
    elif rCorU and flipEdgeInsert: # Case 36
        m("U Fi Ui F Ui R U Ri")
    # Edge and Corner in place
    # Case 37 is Lol case, already completed
    elif dCorD and flipEdgeInsert: # Case 38 (Typical flipped f2l pair case)
        m("R2 U2 F R2 Fi U2 Ri U Ri")
    elif fCorD and norEdgeInsert: # Case 39
        m("R2 U2 Ri Ui R Ui Ri U2 Ri")
    elif rCorD and norEdgeInsert: # Case 40
        m("R U2 R U Ri U R U2 R2")
    elif fCorD and flipEdgeInsert: # Case 41
        m("F2 Li Ui L U F Ui F")
    elif rCorD and flipEdgeInsert: # Case 42
        m("R Ui Ri Fi Li U2 L F")

# Returns true if the F2L Corner in FR spot is inserted and oriented correctly
def f2lCorner():
    return a[4][0][2] == a[4][1][1] and a[1][2][2] == a[1][1][1] and a[2][2][2] == a[2][1][1] # Solved spot

# Returns true if the F2L edge in FR spot is inserted and oriented correctly    
def f2lEdge():
    return a[1][1][2] == a[1][1][1] and a[2][2][1] == a[2][1][1] # Solved spot

# Returns true if the F2L edge and corner are properly inserted and orientated in the FR position
def f2lCorrect():
    return f2lCorner() and f2lEdge()

# Returns if the F2L edge is on the top layer at all
def f2lEdgeOnTop():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    # Edge orientations on U layer
    norEdgeFU = a[1][0][1] == fmid and a[0][2][1] == rmid
    norEdgeLU = a[3][1][2] == fmid and a[0][1][0] == rmid
    norEdgeBU = a[5][2][1] == fmid and a[0][0][1] == rmid
    norEdgeRU = a[2][1][0] == fmid and a[0][1][2] == rmid
    norEdgeAny = norEdgeFU or norEdgeLU or norEdgeBU or norEdgeRU
    flipEdgeFU = a[0][2][1] == fmid and a[1][0][1] == rmid
    flipEdgeLU = a[0][1][0] == fmid and a[3][1][2] == rmid
    flipEdgeBU = a[0][0][1] == fmid and a[5][2][1] == rmid
    flipEdgeRU = a[0][1][2] == fmid and a[2][1][0] == rmid
    flipEdgeAny = flipEdgeFU or flipEdgeLU or flipEdgeBU or flipEdgeRU
    return norEdgeAny or flipEdgeAny

# Returns true if the F2L edge is inserted (can be properly oriented or flipped)
def f2lEdgeInserted():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    # Edge orientations for normal or flipped insertion into slot
    norEdgeInsert = a[1][1][2] == fmid and a[2][2][1] == rmid # Solved spot
    flipEdgeInsert = a[2][2][1] == fmid and a[1][1][2] == rmid
    return norEdgeInsert or flipEdgeInsert

# Determines if a specific F2L edge (BR, BL, FL, FR) is inserted
def f2lEdgeInserted2(p):
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    # Edge orientations for normal or flipped insertion into slot
    norEdgeInsert = a[1][1][2] == fmid and a[2][2][1] == rmid # Solved spot
    flipEdgeInsert = a[2][2][1] == fmid and a[1][1][2] == rmid
    # Edge orientations in comparison to Front and Right colors
    BR = (a[5][1][2] == fmid and a[2][0][1] == rmid) or (a[5][1][2] == rmid and a[2][0][1] == fmid)
    BL = (a[3][0][1] == fmid and a[5][1][0] == rmid) or (a[3][0][1] == rmid and a[5][1][0] == fmid)
    FL = (a[3][2][1] == fmid and a[1][1][0] == rmid) or (a[3][2][1] == rmid and a[1][1][0] == fmid)
    
    if p == "BR":
        return BR
    elif p == "BL":
        return BL
    elif p == "FL":
        return FL
    elif p == "FR":
        return norEdgeInsert or flipEdgeInsert
    return False
            
# Returns true if F2L corner is inserted (doesn't have to be oriented correctly)
def f2lCornerInserted():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    dmid = a[4][1][1]
    # Corner orientations for correct location in D layer
    fCorD = a[1][2][2] == dmid and a[2][2][2] == fmid and a[4][0][2] == rmid
    rCorD = a[2][2][2] == dmid and a[4][0][2] == fmid and a[1][2][2] == rmid
    dCorD = a[4][0][2] == dmid and a[1][2][2] == fmid and a[2][2][2] == rmid # Solved spot
    return fCorD or rCorD or dCorD

# Returns true if there is an F2L corner located in the FR orientation on the U layer
def f2lFRCor():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    dmid = a[4][1][1]
    # Corner orientations if in U layer
    fCorU = a[1][0][2] == dmid and a[0][2][2] == fmid and a[2][2][0] == rmid
    rCorU = a[2][2][0] == dmid and a[1][0][2] == fmid and a[0][2][2] == rmid
    uCorU = a[0][2][2] == dmid and a[2][2][0] == fmid and a[1][0][2] == rmid
    return fCorU or rCorU or uCorU

# Returns true if there is an F2L Edge located in the FU position on the U layer
def f2lFUEdge():
    rmid = a[2][1][1]
    fmid = a[1][1][1]
    norEdgeFU = a[1][0][1] == fmid and a[0][2][1] == rmid
    flipEdgeFU = a[0][2][1] == fmid and a[1][0][1] == rmid
    return norEdgeFU or flipEdgeFU

# Returns true if F2L corner is located on the U layer
def f2lCornerOnTop():
    wasFound = False
    for i in range(4): # Does 4 U moves to find the corner
        if f2lFRCor():
            wasFound = True
        m("U")
    return wasFound

# Returns the location of the corner that belongs in the FR spot (BR, BL, FL, or FR)
def f2lCornerCheck():
    r = "FR"
    count = 0
    while count < 4:
        if count == 0:
            if f2lCornerInserted():
                r = "FR"
        elif count == 1:
            if f2lCornerInserted():
                r = "FL"
        elif count == 2:
            if f2lCornerInserted():
                r = "BL"
        elif count == 3:
            if f2lCornerInserted():
                r = "BR"
        m("D")
        count += 1
    return r

# Returns the location of the edge that belongs in the FR spot (BR, BL, FL, or FR)
def f2lEdgeCheck():
    if f2lEdgeInserted2("FL"):
        return "FL"
    elif f2lEdgeInserted2("BL"):
        return "BL"
    elif f2lEdgeInserted2("BR"):
        return "BR"
    elif f2lEdgeInserted2("FR"):
        return "FR"
    else:
        raise Exception("f2lEdgeCheck() Exception")
    
# Handles the case where the Edge is inserted, but the corner is not
def f2lEdgeNoCorner():
    topEdgeTop = a[0][2][1]
    topEdgeFront = a[1][0][1]
    rmid = a[2][1][1]
    bmid = a[5][1][1]
    lmid = a[3][1][1]
    fmid = a[1][1][1]
    # For comparing the front edge to other various edges for advanced algs/lookahead
    BREdge = (topEdgeTop == rmid or topEdgeTop == bmid) and (topEdgeFront == rmid or topEdgeFront == bmid)
    BLEdge = (topEdgeTop == lmid or topEdgeTop == bmid) and (topEdgeFront == lmid or topEdgeFront == bmid)
    FLEdge = (topEdgeTop == fmid or topEdgeTop == lmid) and (topEdgeFront == fmid or topEdgeFront == lmid)
    if f2lCornerOnTop():
        while True:
            solveFrontSlot()
            if f2lCorrect():
                break
            m("U")
    else:
        if f2lCornerCheck() == "BR":
            if BREdge:
                m("Ri Ui R U2")
            else:
                m("Ri U R U")
        elif f2lCornerCheck() == "BL":
            if BLEdge:
                m("L U Li U")
            else:
                m("L Ui Li U2")
        elif f2lCornerCheck() == "FL":
            if FLEdge:
                m("Li U L Ui")
            else:
                m("Li Ui L")
    solveFrontSlot()

    if not f2lCorrect():
        raise Exception("Exception found in f2lEdgeNoCorner()")
    
# Handles the case where the corner is inserted, but the edge is not
def f2lCornerNoEdge():
    topEdgeTop = a[0][2][1]
    topEdgeFront = a[1][0][1]
    rmid = a[2][1][1]
    bmid = a[5][1][1]
    lmid = a[3][1][1]
    fmid = a[1][1][1]
    # For comparing the front edge to other various edges for advanced algs/lookahead
    BREdge = (topEdgeTop == rmid or topEdgeTop == bmid) and (topEdgeFront == rmid or topEdgeFront == bmid)
    BLEdge = (topEdgeTop == lmid or topEdgeTop == bmid) and (topEdgeFront == lmid or topEdgeFront == bmid)
    FLEdge = (topEdgeTop == fmid or topEdgeTop == lmid) and (topEdgeFront == fmid or topEdgeFront == lmid)
    if f2lEdgeOnTop():
        while True:
            solveFrontSlot()
            if f2lCorrect():
                break
            m("U")
    else:
        if f2lEdgeCheck() == "BR":
            if BREdge:
                m("Ri Ui R U2")
            else:
                m("Ri U R U")
        elif f2lEdgeCheck() == "BL":
            if BLEdge:
                m("L U Li U")
            else:
                m("L Ui Li U2")
        elif f2lEdgeCheck() == "FL":
            if FLEdge:
                m("Li U L Ui")
            else:
                m("Li Ui L")
    solveFrontSlot()

    if not f2lCorrect():
        raise Exception("Exception found in f2lCornerNoEdge()")

# Handles the case where the corner is on top, and the edge is not (edge must be in another slot)
def f2lCornerTopNoEdge():
    topEdgeTop = a[0][2][1]
    topEdgeFront = a[1][0][1]
    rmid = a[2][1][1]
    bmid = a[5][1][1]
    lmid = a[3][1][1]
    fmid = a[1][1][1]
    # For comparing the front edge to other various edges for advanced algs/lookahead
    BREdge = (topEdgeTop == rmid or topEdgeTop == bmid) and (topEdgeFront == rmid or topEdgeFront == bmid)
    BLEdge = (topEdgeTop == lmid or topEdgeTop == bmid) and (topEdgeFront == lmid or topEdgeFront == bmid)
    FLEdge = (topEdgeTop == fmid or topEdgeTop == lmid) and (topEdgeFront == fmid or topEdgeFront == lmid)

    # Turn the top until the corner on the U face is in the proper position
    while True:
        if f2lFRCor():
            break
        m("U")
    # Check additional edges to choose a more fitting algorithm
    if f2lEdgeCheck() == "BR":
        if BREdge:
            m("Ri Ui R")
        else:
            m("Ri U R")
    elif f2lEdgeCheck() == "BL":
        if BLEdge:
            m("U2 L Ui Li")
        else:
            m("L Ui Li U")
    elif f2lEdgeCheck() == "FL":
        if FLEdge:
            m("U2 Li Ui L U2")
        else:
            m("Li Ui L U")
    solveFrontSlot()

    if not f2lCorrect():
        raise Exception("Exception found in f2lCornerTopNoEdge()")

# Handles the case where the edge is on top, and the corner is not (corner must be in another slot)
def f2lEdgeTopNoCorner():
    BackEdgeTop = a[0][0][1]
    BackEdgeBack = a[5][2][1]
    rmid = a[2][1][1]
    bmid = a[5][1][1]
    lmid = a[3][1][1]
    fmid = a[1][1][1]
    rs1 = BackEdgeTop == rmid or BackEdgeTop == bmid
    rs2 = BackEdgeBack == rmid or BackEdgeBack == bmid
    # For comparing the back edge to other various edges for advanced algs/lookahead
    BREdge = rs1 and rs2
    BLEdge = (BackEdgeTop == lmid or BackEdgeTop == bmid) and (BackEdgeBack == lmid or BackEdgeBack == bmid)
    FLEdge = (BackEdgeTop == fmid or BackEdgeTop == lmid) and (BackEdgeBack == fmid or BackEdgeBack == lmid)

    # Turn the top until the corner on the U face is in the proper position
    while True:
        if f2lFUEdge():
            break
        m("U")
    # Check additional edges to choose a more fitting algorithm
    if f2lCornerCheck() == "BR":
        if BREdge:
            m("Ri U R U")
        else:
            m("Ui Ri U R U")
    elif f2lCornerCheck() == "BL":
        if BLEdge:
            m("L Ui Li U2")
        else:
            m("U2 L U2 Li")
    elif f2lCornerCheck() == "FL":
        if FLEdge:
            m("Li Ui L")
        else:
            m("U Li Ui L")
    solveFrontSlot()

    if not f2lCorrect():
        raise Exception("Exception found in f2lEdgeTopNoCorner()")
    
# Handles the case where the edge or corner are not on top, and not inserted properly (both must be in other slots)
def f2lNoEdgeOrCorner():
    # Strategy: find the corner and get it out, then check for a solved state.
    # If not solved, follow f2lCornerTopNoEdge() logic.
    BackEdgeTop = a[0][0][1]
    BackEdgeBack = a[5][2][1]
    rmid = a[2][1][1]
    bmid = a[5][1][1]
    lmid = a[3][1][1]
    fmid = a[1][1][1]
    # For comparing the back edge to other various edges for advanced algs/lookahead
    BREdge = (BackEdgeTop == rmid or BackEdgeTop == bmid) and (BackEdgeBack == rmid or BackEdgeBack == bmid)
    BLEdge = (BackEdgeTop == lmid or BackEdgeTop == bmid) and (BackEdgeBack == lmid or BackEdgeBack == bmid)
    FLEdge = (BackEdgeTop == fmid or BackEdgeTop == lmid) and (BackEdgeBack == fmid or BackEdgeBack == lmid)
    
    # Check additional edges to choose a more fitting algorithm
    if f2lCornerCheck() == "BR":
        if BREdge:
            m("Ri U R U")
        else:
            m("Ui Ri U R U")
    elif f2lCornerCheck() == "BL":
        if BLEdge:
            m("L Ui Li U2")
        else:
            m("U2 L U2 Li")
    elif f2lCornerCheck() == "FL":
        if FLEdge:
            m("Li Ui L")
        else:
            m("U Li Ui L")
    solveFrontSlot()

    if f2lCorrect():
        return
    else:
        f2lCornerTopNoEdge()

    if not f2lCorrect():
        raise Exception("Exception found in f2lNoEdgeOrCorner()")

# Returns true if the F2L is completed
def isf2lDone():
    rside = a[2][0][1] == a[2][0][2] == a[2][1][1] == a[2][1][2] == a[2][2][1] == a[2][2][2]
    bside = a[5][0][0] == a[5][0][1] == a[5][0][2] == a[5][1][0] == a[5][1][1] == a[5][1][2]
    lside = a[3][0][0] == a[3][0][1] == a[3][1][0] == a[3][1][1] == a[3][2][0] == a[3][2][1]
    fside = a[1][1][0] == a[1][1][1] == a[1][1][2] == a[1][2][0] == a[1][2][1] == a[1][2][2]
    return rside and bside and lside and fside

# F2L will solve the first 2 layers, checks for each case, then does a Y move to check the next
def f2l():
    pairsSolved = 0
    uMoves = 0
    while pairsSolved < 4:
        if not f2lCorrect():
            while uMoves < 4: # 4 U moves before checking rare cases
                solveFrontSlot()
                if f2lCorrect():
                    pairsSolved += 1
                    f2l_list.append("Normal Case")
                    break
                else:
                    f2l_list.append("Scanning")
                    uMoves += 1
                    m("U")
            if not f2lCorrect(): # If not solved after U moves, handle rare cases
                if not f2lCornerInserted() and f2lEdgeInserted():
                    f2l_list.append("Rare case 1")
                    f2lEdgeNoCorner()
                    pairsSolved += 1
                elif not f2lEdgeInserted() and f2lCornerInserted():
                    f2l_list.append("Rare case 2")
                    f2lCornerNoEdge()
                    pairsSolved += 1
                # At this point, they can't be inserted, must be in U or other spot
                elif not f2lEdgeOnTop() and f2lCornerOnTop():
                    f2l_list.append("Rare Case 3")
                    f2lCornerTopNoEdge()
                    pairsSolved += 1
                elif f2lEdgeOnTop() and not f2lCornerOnTop():
                    f2l_list.append("Rare Case 4")
                    f2lEdgeTopNoCorner()
                    solveFrontSlot()
                    pairsSolved += 1
                elif not f2lEdgeOnTop() and not f2lCornerOnTop():
                    f2l_list.append("Rare Case 5")
                    f2lNoEdgeOrCorner()
                    pairsSolved += 1
                else:
                    raise Exception("f2l Impossible Case Exception")
        else:
            pairsSolved += 1
        f2l_list.append("We have ")
        f2l_list.append(str(pairsSolved))
        uMoves = 0
        m("Y") # Rotate cube to solve next F2L slot
    assert(isf2lDone())

# Checks for the "fish" pattern (OLL case)
def fish():
    return [a[0][0][0], a[0][0][2], a[0][2][0], a[0][2][2]].count(a[0][1][1]) == 1

# Performs the Sune algorithm
def sune():
    m("R U Ri U R U2 Ri")

# Performs the Anti-Sune algorithm
def antisune():
    m("R U2 Ri Ui R Ui Ri")

# Orients the top layer to achieve the "fish" pattern
def getfish():
    for i in range(4):
        if fish():
            return
        sune()
        if fish():
            return
        antisune()
        m("U")
    assert fish()

# Solves OLL (Orientation of the Last Layer)
def bOLL():
    getfish()
    if fish():
        while a[0][0][2] != a[0][1][1]: # Align fish head
            m("U")
        if a[1][0][0] == a[0][1][1]: # Specific OLL case
            antisune()
        elif a[5][2][0] == a[0][1][1]: # Specific OLL case
            m("U2"); sune();
        else:
            raise Exception("Something went wrong")
    else:
        raise Exception("Fish not set up")
    assert isTopSolved()

# Returns the state of the top layer corners (True if correctly oriented)
def getCornerState():
    corner0 = a[1][0][0] == a[1][1][1] and a[3][2][2] == a[3][1][1]
    corner1 = a[1][0][2] == a[1][1][1] and a[2][2][0] == a[2][1][1]
    corner2 = a[5][2][2] == a[5][1][1] and a[2][0][0] == a[2][1][1]
    corner3 = a[5][2][0] == a[5][1][1] and a[3][0][2] == a[3][1][1]
    return [corner0, corner1, corner2, corner3]

# Permutes the top layer corners
def permuteCorners():
    for i in range(2):
        for j in range(4):
            num = getCornerState().count(True)
            if num == 4: # All corners permuted
                return
            if num == 1: # One corner permuted, apply T-perm or J-perm
                index = getCornerState().index(True)
                for k in range(index):
                    m("Y") # Rotate cube to align permuted corner
                if a[1][0][2] == a[2][1][1]: # T-perm
                    m("R2 B2 R F Ri B2 R Fi R")
                else: # J-perm
                    m("Ri F Ri B2 R Fi Ri B2 R2")
                for f in range(index):
                    m("Yi") # Rotate cube back
                return
            m("U") # Rotate U face to find permuted corner
        m("R2 B2 R F Ri B2 R Fi R") # Apply algorithm if no corners are permuted

# Permutes the top layer edges (H, Z, or U perms)
def permuteEdges():
    if all(getEdgeState()): # All edges permuted
        return
    if a[1][0][1] == a[5][1][1] and a[5][2][1] == a[1][1][1]: # H perm
        m("R2 U2 R U2 R2 U2 R2 U2 R U2 R2")
    elif a[1][0][1] == a[2][1][1] and a[2][1][0] == a[1][1][1]: # Normal Z perm
        m("U Ri Ui R Ui R U R Ui Ri U R U R2 Ui Ri U")
    elif a[1][0][1] == a[3][1][1] and a[3][1][2] == a[1][1][1]: # Not oriented Z perm
        m("Ri Ui R Ui R U R Ui Ri U R U R2 Ui Ri U2")
    else: # U perm (clockwise or counter-clockwise)
        uNum = 0
        while True:
            if a[5][2][0] == a[5][2][1] == a[5][2][2]: # Solid bar is on back
                if a[3][1][2] == a[1][0][0]: # Counterclockwise cycle
                    m("R Ui R U R U R Ui Ri Ui R2")
                    break
                else: # Clockwise cycle
                    m("R2 U R U Ri Ui Ri Ui Ri U Ri")
                    break
            else:
                m("U")
                uNum += 1
        for x in range(uNum):
            m("Ui")

# Returns the state of the top layer edges (True if correctly permuted)
def getEdgeState():
    fEdge = a[1][0][1] == a[1][1][1]
    rEdge = a[2][1][0] == a[2][1][1]
    bEdge = a[5][2][1] == a[5][1][1]
    lEdge = a[3][1][2] == a[3][1][1]
    return [fEdge, rEdge, bEdge, lEdge]
        
# Solves the top layer corners
def topCorners():
    permuteCorners()
    assert all(getCornerState())

# Solves the top layer edges
def topEdges():
    permuteEdges()
    assert all(getEdgeState())

# Solves PLL (Permutation of the Last Layer)
def bPLL():
    topCorners()
    topEdges()

# Checks if the entire cube is solved
def isSolved():
    uside = a[0][0][0] == a[0][0][1] == a[0][0][2] == a[0][1][0] == a[0][1][1] == a[0][1][2] == a[0][2][0] == a[0][2][1] == a[0][2][2]
    fside = a[1][0][0] == a[1][0][1] == a[1][0][2] == a[1][1][0] == a[1][1][1] == a[1][1][2] == a[1][2][0] == a[1][2][1] == a[1][2][2]
    rside = a[2][0][0] == a[2][0][1] == a[2][0][2] == a[2][1][0] == a[2][1][1] == a[2][1][2] == a[2][2][0] == a[2][2][1] == a[2][2][2]
    lside = a[3][0][0] == a[3][0][1] == a[3][0][2] == a[3][1][0] == a[3][1][1] == a[3][1][2] == a[3][2][0] == a[3][2][1] == a[3][2][2]
    dside = a[4][0][0] == a[4][0][1] == a[4][0][2] == a[4][1][0] == a[4][1][1] == a[4][1][2] == a[4][2][0] == a[4][2][1] == a[4][2][2]
    bside = a[5][0][0] == a[5][0][1] == a[5][0][2] == a[5][1][0] == a[5][1][1] == a[5][1][2] == a[5][2][0] == a[5][2][1] == a[5][2][2]
    return uside and fside and rside and lside and dside and bside

# Solves the cube using the CFOP method
def solve():
    cross()
    simplify_moves()
    step_moves_list[0] = solution_length # Moves for Cross
    f2l()
    simplify_moves()
    step_moves_list[1] = solution_length - step_moves_list[0] # Moves for F2L
    topCross() # OLL Cross
    getfish() # OLL Corners
    bOLL() # OLL Final
    simplify_moves()
    step_moves_list[2] = solution_length - step_moves_list[1] - step_moves_list[0] # Moves for OLL
    bPLL() # PLL
    simplify_moves()
    step_moves_list[3] = solution_length - step_moves_list[2] - step_moves_list[1] - step_moves_list[0] # Moves for PLL
    assert(isSolved())

# Performs solve simulations and returns statistics (best/worst solve length and scramble)
def simulation(simNum):
    global a
    bestScram = []
    worstScram = []
    best = 200
    worst = 0
    Bestnumber = 0
    WorstNumber = 0
    if simNum.get() >= 50000:
        print("Don't do over 50,000 solves at once")
        return
    for i in range(simNum.get()):
        a = make_cube()
        step_moves_list = [0,0,0,0]
        f2l_list = []
        moves_list = []
        last_scramble=[]
        scramble(25)
        solve()
        simplify_moves()
        if solution_length < best:
            best = solution_length
            bestScram = get_scramble()
            Bestnumber = i
        if solution_length > worst:
            worst = solution_length
            worstScram = get_scramble()
            WorstNumber = i
    return [best, Bestnumber, bestScram, worst, WorstNumber, worstScram]
   
######################################################################################################
# Below is all the work for the GUI portion of the Cube Solver
######################################################################################################
# Globals used for the GUI
root = None
frame = None
canvas = None
ScrambleLabel = None
SolutionLabel = None
SolutionNumberLabel = None
F2LNumberLabel = None
CrossNumberLabel = None
OLLNumberLabel = None
PLLNumberLabel = None
SimulateBestLabel = None
SimulateWorstLabel = None
CurrentMoveLabel = None # Label to show the current animated move
speed_scale = None # Slider for animation speed

# Draws a new canvas on the root window
def drawCanvas(root):
    canvas=tk.Canvas(root, width=320, height=250, background='lightgrey')
    canvas.grid(row=0,column=0, padx=5, pady=5, rowspan=2) # Span across two rows
    return canvas

# Returns the hex color code for a given cube face element
def getColor(element):
    if element == 'B':
        return "#0051ba" # Blue
    elif element == 'W':
        return "white"
    elif element == 'G':
        return "#009e60" # Green
    elif element == 'Y':
        return "#ffd500" # Yellow
    elif element == 'O':
        return "#ff5800" # Orange
    elif element == 'R':
        return "#c41e3a" # Red

# Draws the cube on the canvas using a 2D flat view
def drawCube():
    global canvas
    if not canvas: return
    canvas.delete(ALL) # Clear previous drawing
    
    # Define size and layout for the 2D flat view
    tile_size = 25
    margin = 5
    
    # Offsets for each face in a 4x3 grid of 3x3 tiles
    # Layout is a standard cube net:
    #       Up
    # Left Front Right Back
    #      Down
    face_offsets = {
        0: (1, 0),  # Up (White)
        3: (0, 1),  # Left (Orange)
        1: (1, 1),  # Front (Green)
        2: (2, 1),  # Right (Red)
        5: (3, 1),  # Back (Blue)
        4: (1, 2),  # Down (Yellow)
    }

    # Face indices in the order they appear in the global 'a' list
    # 0:U, 1:F, 2:R, 3:L, 4:D, 5:B
    for face_idx, (col_offset, row_offset) in face_offsets.items():
        for row in range(3):
            for col in range(3):
                # Calculate top-left and bottom-right coordinates for the rectangle
                x1 = (col_offset * 3 + col) * tile_size + margin
                y1 = (row_offset * 3 + row) * tile_size + margin
                x2 = x1 + tile_size
                y2 = y1 + tile_size
                
                # Get color for the sticker
                color = getColor(a[face_idx][row][col])
                
                # Draw the sticker
                canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#000", width=2)

# Creates a new instance of a cube to be solved and resets GUI labels
def GUInewCube():
    global canvas, ScrambleLabel, SolutionLabel, SolutionNumberLabel, a, step_moves_list, CurrentMoveLabel
    global PLLNumberLabel,F2LNumberLabel, CrossNumberLabel,OLLNumberLabel, f2l_list, moves_list
    step_moves_list = [0,0,0,0]
    a = make_cube()
    f2l_list = []
    moves_list = []
    ScrambleLabel.configure(text="Scramble will be displayed here")
    SolutionLabel.configure(text="Solution will be displayed here")
    SolutionNumberLabel.configure(text=0)
    CrossNumberLabel.configure(text=step_moves_list[0])
    F2LNumberLabel.configure(text=step_moves_list[1])
    OLLNumberLabel.configure(text=step_moves_list[2])
    PLLNumberLabel.configure(text=step_moves_list[3])
    CurrentMoveLabel.configure(text="Move: -")
    drawCube()

# Applies a move from the EntryBox and redraws the cube
def GUImakeMove(move):
    global canvas
    if move.get() == "":
        return
    m(move.get())
    drawCube()

# Scrambles the cube randomly (25 moves) and updates the GUI
def GUIScramble():
    global ScrambleLabel, canvas
    scramble(25)
    ScrambleLabel.configure(text=get_scramble())
    drawCube()

# Applies a custom scramble from the Entry and updates the GUI
def GUIcustomScramble(scram):
    global ScrambleLabel, canvas
    if scram.get() == "":
        ScrambleLabel.configure(text="Scramble will be displayed here")
        return
    scramble(scram.get())
    ScrambleLabel.configure(text=get_scramble())
    drawCube()

# Recursively steps through the solution moves and animates them
def animate_solution(moves_to_animate, index=0):
    global a, canvas, root, CurrentMoveLabel, speed_scale
    if index >= len(moves_to_animate):
        # After animation is complete, update the labels with final counts
        SolutionLabel.configure(text=get_moves())
        SolutionNumberLabel.configure(text=solution_length)
        CrossNumberLabel.configure(text=step_moves_list[0])
        F2LNumberLabel.configure(text=step_moves_list[1])
        OLLNumberLabel.configure(text=step_moves_list[2])
        PLLNumberLabel.configure(text=step_moves_list[3])
        CurrentMoveLabel.configure(text="Move: Done!")
        return

    # Update the label with the current move
    current_move_text = moves_to_animate[index].replace("i", "'")
    CurrentMoveLabel.configure(text=f"Move: {current_move_text}")

    # Apply the current move from the list
    move(moves_to_animate[index])
    
    # Redraw the cube to show the new state
    drawCube()
    
    # Get the delay from the speed scale
    delay = speed_scale.get()
    
    # Schedule the next frame of the animation
    root.after(delay, lambda: animate_solution(moves_to_animate, index + 1))

# Solves the cube and triggers the animation
def GUISolve():
    global canvas, SolutionLabel, SolutionNumberLabel, step_moves_list, a, moves_list, CurrentMoveLabel
    global PLLNumberLabel,F2LNumberLabel, CrossNumberLabel,OLLNumberLabel

    # 1. Save the current scrambled state before the solver modifies it
    scrambled_state = copy.deepcopy(a)
    
    # 2. Run the solver. This solves the global 'a' and populates 'moves_list' with the solution
    solve()
    
    # 3. Get a copy of the solution moves to use for the animation
    moves_to_animate = moves_list[:]
    
    # 4. Reset the global cube 'a' back to the scrambled state to start the animation from the beginning
    a = scrambled_state
    
    # 5. Reset current move label and start the animation from the first move
    CurrentMoveLabel.configure(text="Move: -")
    animate_solution(moves_to_animate)

# Allows the user to go through the solve one step at a time (Cross, F2L, OLL, PLL)
def GUIstepSolve(step):
    global SolutionLabel, SolutionNumberLabel, canvas, step_moves_list
    global PLLNumberLabel,F2LNumberLabel, CrossNumberLabel,OLLNumberLabel
    if step == "cross":
        cross()
        simplify_moves()
        step_moves_list[0] = solution_length
    elif step == "f2l" or step == "F2L":
        f2l()
        simplify_moves()
        step_moves_list[1] = solution_length - step_moves_list[0]
    elif step == "OLL":
        topCross()
        getfish()
        bOLL()
        simplify_moves()
        step_moves_list[2] = solution_length - step_moves_list[1] - step_moves_list[0]
    elif step == "PLL":
        bPLL()
        simplify_moves()
        step_moves_list[3] = solution_length - step_moves_list[2] - step_moves_list[1] - step_moves_list[0]
        assert(isSolved())
        
    SolutionLabel.configure(text=get_moves())
    SolutionNumberLabel.configure(text=solution_length)
    CrossNumberLabel.configure(text=step_moves_list[0])
    F2LNumberLabel.configure(text=step_moves_list[1])
    OLLNumberLabel.configure(text=step_moves_list[2])
    PLLNumberLabel.configure(text=step_moves_list[3])
    drawCube()

# Copies the given string to the user's clipboard
def GUItoClipboard(word):
    r = Tk()
    r.withdraw()
    r.clipboard_clear()
    r.clipboard_append(word)
    r.destroy()

# Exports the solve and solution to alg.cubing.net
def GUIexportSolve():
    sCopy = copy.deepcopy(get_scramble())
    mCopy = copy.deepcopy(get_moves())

    sCopy = str.replace(sCopy, "'", "-")
    sCopy = str.replace(sCopy, " ", "_")
    mCopy = str.replace(mCopy, "'", "-")
    mCopy = str.replace(mCopy, " ", "_")
    
    url = "https://alg.cubing.net/?setup=" + sCopy + "&alg=" + mCopy
    webbrowser.open_new(url)

# Rotates the cube along the Y-axis (Y or Yi)
def GUIyRotation(given):
    global canvas
    if given == "Y" or given == "y":
        move('y')
    elif given == "Yi" or given == "Y'" or given == "yi" or given == "y'":
        move('yi')
    drawCube()

# Runs solve simulations and updates GUI with best/worst results
def GUISimulation(simNum):
    global SimulateBestLabel, SimulateWorstLabel
    simResults = simulation(simNum)
    s = StringVar(value=simResults[2])
    GUIcustomScramble(s)
    GUISolve()
    SimulateBestLabel.configure(text = str(simResults[1] + 1) + " out of " + str(simNum.get()) + " with " + str(solution_length) + " moves")
    SimulateWorstLabel.configure(text = str(simResults[4] +1) + " out of " + str(simNum.get()) + " with " + str(simResults[3]) + " moves")

# Initializes and displays the main GUI window
def GUI():
    global root
    root = tk.Tk()
    root.geometry("700x550+50+50") 
    root.wm_title("Rubiks Cube Solver")
    root.resizable(True, True) 
    GUIy()
    root.mainloop()
 
# Creates all GUI elements (buttons, labels, etc.) and adds them to the frame
def GUIy():
    global root, canvas, ScrambleLabel, SolutionLabel, SolutionNumberLabel, frame, speed_scale, CurrentMoveLabel
    global PLLNumberLabel,F2LNumberLabel, CrossNumberLabel,OLLNumberLabel, SimulateBestLabel, SimulateWorstLabel
    
    canvas = drawCanvas(root)
    
    # Locals
    move_entry_var = StringVar(value="")
    scram_entry_var = StringVar(value="")
    simNum = IntVar() # Simulation Number
    
    # Frame for controls, placed to the right of the canvas
    frame = Frame(root)
    frame.grid(row=0,column=1, sticky="n", padx=10)

    # Frame for animation controls, placed below the canvas
    anim_frame = Frame(root)
    anim_frame.grid(row=2, column=0, pady=5)

    # --- Controls Frame ---
    
    # Row 0 - Welcome label and new cube button
    Label(frame, text = "Rubiks Cube Solver", font=("Helvetica", 12, "bold")).grid(row=0,column=0, columnspan=2, pady=(0,10))
    Button(frame,text="New Cube", command = GUInewCube).grid(row=1, column=0, sticky="ew")
    Button(frame,text="Export to Web", command = GUIexportSolve).grid(row=1, column=1, sticky="ew")

    # Row 4 - Scramble controls
    Label(frame, text="Scramble:").grid(row=4, column=0, columnspan=2, sticky="w", pady=(10,0))
    
    Button(frame, text="Random Scramble",bg="lightgreen", command = GUIScramble).grid(row=6, column=0, sticky="ew")
    
    ScrambleLabel = Label(frame, text="Scramble will be displayed here",wraplength=300, justify=CENTER, height = 2)
    ScrambleLabel.grid(row=7,column=0, columnspan=2)
    Button(frame, text="Copy Scramble",bg="#E0E0E0", command = lambda: GUItoClipboard(get_scramble())).grid(row = 8, column=0, columnspan=2, sticky="ew")

    # Row 9 - Solve controls
    Label(frame, text="Solve:").grid(row=9, column=0, columnspan=2, sticky="w", pady=(10,0))
    Button(frame, text="Solve Cube",bg="#FF8C8C",font=("Helvetica", 10, "bold"), command = GUISolve).grid(row = 10, column = 0, columnspan=2, sticky="ew")
    Button(frame, text="Copy Solution",bg="#E0E0E0", command = lambda: GUItoClipboard(get_moves())).grid(row = 12, column=0, columnspan=2, sticky="ew")

    SolutionLabel = Label(frame, text="Solution will be displayed here", wraplength = 320, justify=CENTER, height = 6)
    SolutionLabel.grid(row=11, column=0, columnspan=2)
    
    # Row 13 - Move counts
    moves_frame = Frame(frame, borderwidth=1, relief="groove")
    moves_frame.grid(row=13, column=0, columnspan=2, pady=5, sticky="ew")
    Label(moves_frame, text="Total Moves:").grid(row=0, column=0,sticky="e")
    SolutionNumberLabel = Label(moves_frame, text="0")
    SolutionNumberLabel.grid(row=0, column=1,sticky="w")
    Label(moves_frame, text="Cross:").grid(row=1,column=0,sticky="e")
    CrossNumberLabel = Label(moves_frame,text="0")
    CrossNumberLabel.grid(row=1, column=1,sticky="w")
    Label(moves_frame, text= "F2L:").grid(row = 2, column=0,sticky="e")
    F2LNumberLabel = Label(moves_frame,text="0")
    F2LNumberLabel.grid(row=2, column=1,sticky="w")
    Label(moves_frame,text="OLL:").grid(row=3, column=0,sticky="e")
    OLLNumberLabel = Label(moves_frame,text="0")
    OLLNumberLabel.grid(row=3, column=1,sticky="w")
    Label(moves_frame,text="PLL:").grid(row=4, column=0,sticky="e")
    PLLNumberLabel = Label(moves_frame, text="0")
    PLLNumberLabel.grid(row=4, column=1,sticky="w")

    # --- Animation Control Frame ---
    CurrentMoveLabel = Label(anim_frame, text="Move: -", font=("Helvetica", 12, "bold"), width=15)
    CurrentMoveLabel.grid(row=0, column=0, padx=10)
    
    speed_scale = Scale(anim_frame, from_=50, to=1000, orient=HORIZONTAL, label="Animation Speed (ms)", length=200)
    speed_scale.set(150) # Default value
    speed_scale.grid(row=0, column=1, padx=10)
    
    drawCube() # Initial draw

# Main execution
if __name__ == "__main__":
    GUI()