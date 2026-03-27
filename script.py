#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
#import random
import csv
from PIL import Image, ImageDraw, ImageFont
import modules as mdl

path = os.getcwd()
rsc = os.path.join(path, 'rsc')


class Card():
    def __init__(self):
        self.fuente = ImageFont.truetype(rsc + '/ubuntu.ttf', 160)
        self.fuente_sub = ImageFont.truetype(rsc + '/ubuntu.ttf', 120)
        self.color1 = 'white'
        self.color2 = 'lime'
        self.bg = rsc + 'black.png'
        self.img_db = []
        self.save_folder = os.path.join(path, "flashcards")

    def make_folder(self):
        try:
            os.mkdir(self.save_folder)
        except FileExistsError:
            pass

    def chdir_folder(self):
        os.chdir(self.save_folder)

    def design_chooser(self, choice):
        # choice=random.randint(1,3)
        if choice == 1:
            self.bg = rsc + '/mate.png'
            self.color1, self.color2 = 'black', 'gray'
        else:
            self.bg = rsc + '/black.png'
            self.color1, self.color2 = 'white', 'lime'

    def format_lines(self, txt):
        largo = len(txt)
        if largo < 19:
            txt = txt
        elif 19 <= largo < 36:
            txt = mdl.two_lines(txt)
        elif 36 <= largo < 52:
            txt = mdl.three_lines(txt)
        else:
            txt = txt[0:51]
        return txt

    def write_subtitle(self, cadena):
        for image in self.img_db:
            img = Image.open(image)
            texto = ImageDraw.Draw(img)
            cadena = self.format_lines(cadena)
            w, h = texto.textsize(cadena, self.fuente_sub)
            position = ((1440 - w) / 2, 399.5)
            texto.text(position, cadena, fill=self.color2, font=self.fuente_sub, align="left")
            img.save(image)
            img.close()
            self.img_db.remove(image)

    def write_title(self, titulo, subcadena):
        img = Image.open(self.bg)  # open image
        texto = ImageDraw.Draw(img)
        w, h = texto.textsize(titulo, self.fuente)
        position = ((1440 - w) / 2, 180)
        texto.text(position, titulo, fill=self.color1, font=self.fuente, align="center")
        name_file = titulo.replace('/', '-')
        name = name_file + '.png'
        self.img_db.append(name)
        img.save(name)
        img.close()
        self.write_subtitle(subcadena)

    def generate(self):
        self.make_folder()
        self.chdir_folder()
        location_csv = os.path.join(path, 'documento.csv')
        with open(location_csv, 'r', ) as file:
            datos = csv.reader(file, delimiter=',')
            for i in datos:
                self.design_chooser(1)
                self.write_title(i[0], i[1])


run = Card()
run.generate()
