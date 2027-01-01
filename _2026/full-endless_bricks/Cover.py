#
# Обложка
#

import numpy as np

from manim import *

from movi_ext import *

from brick_break import BrickBreak

SceneExtension.video_orientation = 'landscape'


#%%
class Cover(BrickBreak):
    
    font = 'Unutterable'
    
    sw = 1
    c = BLUE_A
    
    def construct(self):
        
        #
        ## Камера
        #
        self.set_camera_orientation(phi=60*DEGREES, theta=235*DEGREES, zoom=0.9)


        #
        ## Фон
        #
        shapes = BGSimpleShapes(seed=12)
        
        for shape in shapes:
            shape.rotate(np.random.random() * PI/2)
        
        self.add_fixed_in_frame_mobjects(shapes)
        
        
        #
        ## Кирпичи
        #
        l, w, h    = self.dimensions  # длина, ширина, высота кирпича

        brick = self.make_brick().shift(IN*2)
        
        n = 4
        stack = [
            brick.copy()
            .set_color(BLUE)
            .set_opacity(0.4)
            .set_stroke(opacity=0.4) for _ in range(n)
        ]
        
        def align(mobj, base, idx):
            mobj.next_to(base, OUT, buff=0).shift(l/2 * 1/idx * RIGHT)
        
        align(stack[0], brick, n)
        [align(stack[i], stack[i-1], n-i) for i in range(1,n)]
        
        bricks = VGroup(brick, *stack)
        bricks.shift(3 * LEFT + UP)
        
        self.add(bricks)

        
        #
        ## Антураж с лямбдой и текстом
        #
        uni = CreatureLambda(stroke_width=2.5)
        uni.body.set_color(GOLD_E)
        uni.eyes.set_color(GOLD_A)
        uni.move_to(DR)

        txt = Text(
            'А это\nможно',
            line_spacing=0.8,
            font=self.font,
            color=self.c
        ).scale(0.9)
        
        rec = SurroundingRectangle(
            txt,
            color=self.c,
            buff=MED_SMALL_BUFF,
            corner_radius=0.2,
            stroke_width=self.sw,
            fill_opacity=0.2
        )
        
        c1 = Circle(radius=0.2, color=self.c, stroke_width=self.sw).next_to(rec, DL, buff=0)
        c2 = Circle(radius=c1.radius/1.618, color=self.c, stroke_width=self.sw).next_to(c1, DL, buff=0).shift(0.1*RIGHT)
        
        txt.add(rec, c1, c2)
        txt.next_to(uni, UR, buff=-1).shift(0.5 * RIGHT + 0.7 * UP)
 
        uni.look_at(bricks[3])
        
        grp_all = VGroup(txt, uni, c1, c2)
        grp_all.move_to(3 * RIGHT + 0.5 * DOWN)
        
        self.add_fixed_in_frame_mobjects(grp_all)


#%% Тестовый рендер
if __name__ == '__main__':
    
    from helpers.render import dev_render
    
    dev_render(__file__, Cover)
