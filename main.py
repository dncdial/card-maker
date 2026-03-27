#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import imageio as iio

path = os.getcwd()
rsc = os.path.join(path, 'rsc')


class Card:
    def __init__(self):

        self.colors = ['white', 'black',  'red', 'green', 'yellow', 'blue', 'magenta', 'cyan']
        

        self.bg1 = rsc + '/card1.png'
        self.bg2 = rsc + '/card4.png'
        self.number_files = 0
        self.img_db = []
        self.images = []
        self.data = []
        self.flashcards_folder = os.path.join(path, "flashcards")

    def make_folder(self):
        #MAKE FOLDER TO SAVE FLASHCARDS
        try:
            os.mkdir(self.flashcards_folder)
        except FileExistsError:
            pass

    def chdir_folder(self):
        #CHANGE CWD TO FLASHCARDS FOLDER
        os.chdir(self.flashcards_folder)

    def get_csv(self, csv_file, column: int ):
        df = pd.read_csv(csv_file, header=None, sep='\t')
        for i in df.iloc[:, column]:
            i = i.replace('\n', '').replace('-', '-\n')
            self.data.append(i)

        return self.data

    def write_png(self, bg, color, font_size, side):
        #create a pgn file

        font = ImageFont.truetype(rsc + '/LoveYaLikeASister-Regular.ttf', font_size)

        counter = 1

        for word in self.data:
            img = Image.open(bg)  # open image

            texto = ImageDraw.Draw(img)
            text_box = font.getbbox(word)

            width = (1200 - text_box[2]) / 2
            high = (540 - text_box[3]) / 2
            coordinates = (width , high)
            texto.text(coordinates, word, fill=color, font=font, align="center")
            name = str(counter) + side  + '.png'
            self.img_db.append(name)
            img.save(name)
            counter += 1
            img.close()
        self.data.clear()

    def count_files(self):
        files = os.listdir(self.flashcards_folder)
        self.number_files = int(len(files)/2)+1
        return self.number_files


    def image_db(self):
        self.count_files()

        for i in range(1, self.number_files):
            a = str(i) + '_A.png'
            b = str(i) + '_B.png'
            full_a = os.path.join(self.flashcards_folder, a)
            full_b = os.path.join(self.flashcards_folder, b)
            item = (full_a, full_b)
            self.images.append(item)

        print(len(self.images))

        for i in self.images:
            print(i)



    def make_gif(self):
        num = 1
        for item in self.images:
            images = []
            name = str(num) + '.gif'
            for i in item:
                full_path = os.path.join(self.flashcards_folder, name)
                images.append(iio.v3.imread(i))
                iio.v3.imwrite(full_path, images, extension='.gif', duration=1000, loop=0)
                num += 1

    def delete_pngs(self):
        for i in os.listdir(self.flashcards_folder):
            if i.endswith('.png'):
                os.remove(i)


    def generate(self):
        self.make_folder()
        self.chdir_folder()
        self.delete_pngs()
        location_csv = os.path.join(path, 'documento.csv')
        self.get_csv(location_csv, 0)
        self.write_png(self.bg1, 'yellow', 200,'_A')
        self.get_csv(location_csv, 1)
        self.write_png(self.bg1, 'white', 80,'_B')
        self.image_db()
        self.make_gif()
        self.delete_pngs()




run = Card()
run.generate()
