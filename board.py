# Importing the pyxel library
import pyxel
# Importing the Chef class to be able to use it in the Board class
from chef import Chef
# Importing the Ingredient class


class Board:

    """This class contains a simple board"""
    def __init__(self, width: int, height: int):

        """ Method that creates the board.
        :param width: The width of the board
        :param height: The height of the board
        """
        # Setting the attributes
        self.width = width
        self.height = height
        # The board will contain two Chefs
        self.chef1 = Chef(self.width // 4, self.height // 4, "upper")
        self.chef2 = Chef(self.width * 3 // 4, self.height * 3 // 4, "lower")

        pyxel.init(self.width, self.height, title="Pyxel game demo",
                   display_scale=4)
        # Loading the pyxres file with the images
        pyxel.load("assets/resources.pyxres")
        # Running the game, this will call the update and draw methods in every
        # frame, see API for more
        pyxel.run(self.update, self.draw)

    def draw(self):
        """This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code to draw the
        sprites of the game.
        """
        # Erasing the previous screen
        pyxel.cls(0)
        pyxel.blt(self.chef1.x, self.chef1.y, *self.chef1.image)
        pyxel.blt(self.chef2.x, self.chef2.y, *self.chef2.image)






    def update(self):
        """ This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code that has to
        be executed in every frame. Now it contains the logic to exit the
        program if Q key is pressed and to move the chefs."""
        # To exit the game
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()