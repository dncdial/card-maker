#!/usr/bin/env python
# -*- coding: utf-8 -*-
#import random

def two_lines(txt):
    space = txt.rindex(' ', 4, 20)
    txt = txt[0:space] + '\n' + txt[space:len(txt)]
    return txt


def three_lines(txt):
    space1 = txt.rfind(' ', 4, 20)
    space2 = txt.rfind(' ', 26, 38)
    txt = txt[0:space1] + '\n' + txt[space1:space2] + '\n' + txt[space2:len(txt)]
    return txt
