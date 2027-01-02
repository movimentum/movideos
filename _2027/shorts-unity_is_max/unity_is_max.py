#
# Единица -- наибольшее действительное число
#

from manim import *

from movi_ext import *


#%%
SceneExtension.video_orientation = 'portrait'

np.random.seed(0xDEADBEEF)


#%%
class UnityIsMaxNumber(MovingCameraScene, SceneExtension):
    
    def construct(self):

        bg = BGSimpleShapes(20)
    
        # uni = CreatureUnity(fill_opacity=0.7).scale(0.8).to_corner(UL, buff=LARGE_BUFF).shift(DOWN)
        # uni2 =uni.copy().to_corner(UR, buff=LARGE_BUFF)
        # uni3 =uni.copy().to_edge(DOWN, buff=LARGE_BUFF).shift(UR)
        # uni_grp = VGroup(uni, uni2, uni3)
        
        uni = CreatureUnity(fill_opacity=0.7).scale(0.8).move_to(ORIGIN).shift(UP)
        
        self.play(
            LaggedStart(
                bg.fadein(lag_ratio=0.02, scale=0.2),
                Create(uni),
                # Create(uni2),
                # Create(uni3),
                lag_ratio=0.1
        ))
        
        self.play(uni.look_at(2 * UP + UL))
        self.wait()



#%% Тестовый рендер
if __name__ == '__main__':
    
    from helpers.render import dev_render
    
    dev_render(__file__, UnityIsMaxNumber)
