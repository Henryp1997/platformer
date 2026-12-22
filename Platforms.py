import sys
import pygame as pg
from variables import colours, screen, border_width
from exceptions import OutOfBoundsError


class Platform():
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height


    def draw_rect(self):
        pg.draw.rect(screen, colours["BLUE"], pg.Rect((self.x, self.y), (self.width, self.height)))


class GridPlatform(Platform):
    def __init__(self, xgrid, ygrid, width, height):
        """
        Create a Platform on a fixed grid. `xgrid`, `ygrid`, `width`
        and `height` are all in grid coordinates, not pixel coordinates
        """
        if xgrid > 47 or ygrid > 35 or xgrid + width > 48 or ygrid + height > 36:
            raise OutOfBoundsError("Platform out of bounds")

        x = border_width + (xgrid * 20)
        y = border_width + (ygrid * 20)
        w = width * 20
        h = height * 20
        
        super().__init__(x, y, w, h)
