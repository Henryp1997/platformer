import pygame as pg
from pygame.locals import QUIT
import sys
from variables import colours, screen_x, screen_y, screen, border_width, ASSETS_PATH
from MovableCharacter import MovableCharacter
from Platforms import Platform, GridPlatform

pg.init()
pg.display.set_caption("Platformer")

player = MovableCharacter(
    x=100, y=641, width=32, height=64, sprite=ASSETS_PATH / "manic_miner.png"
)
frame_count = 0
frame_counts = [0, 60]
jumping = False

all_platforms = [
    GridPlatform(0, 35, 48, 1),
    GridPlatform(5, 15, 10, 1),
    GridPlatform(20, 10, 10, 1),
    GridPlatform(20, 25, 10, 1),
    GridPlatform(30, 30, 5, 1),
    GridPlatform(40, 22, 7, 1),
    GridPlatform(25, 17, 15, 1),
    GridPlatform(7, 5, 3, 1)
]

def main():
    while True:
        clock = pg.time.Clock()
        clock.tick(60)
        screen.fill(colours["BLACK"])
        pg.draw.rect(
            screen, colours["GREY1"], pg.Rect((0, 0), (screen_x, screen_y)),
            width=border_width
        )

        for platform_obj in all_platforms:
            platform_obj.draw_rect()

        player.move()
        player.move_up_down()
        player.check_wall_collide()
        player.check_platform_collide(all_platforms)
        player.jump()
        player.draw_rect()

        pg.display.update()

        # update value of last frame so can keep track of time
        player.update_time()

        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()

if __name__ == "__main__":
    main()
