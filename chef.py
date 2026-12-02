from constants import ASSETS

class Chef:
    """ A improved version of the Chef class for the final project. It
    contains properties, setters, a move method and an act method. The sprite
    of the chef is a read only attribute that depends on its position, which
    is a private attribute. """

    def __init__(self, x: int, y: int, pos: str):
        """ Init method of the class
        :param x: the x of the chef
        :param y: the y of the chef
        :param pos: the position of the chef: ("upper", "lower")
        """
        self.x = x
        self.y = y

        POSITIONS = ("upper", "lower")
        if not isinstance(pos, str):
            raise TypeError("The position of the Chef must be a str")
        elif pos.lower() not in POSITIONS:
            raise ValueError("The valid positions are " + str(POSITIONS))
        else:
            # We create it as private constant as Chefs will never change area
            self.__POSITION = pos.lower()

    @property
    def image(self) -> tuple:
        """ The image will be a read only attribute, that will depend initially
         on the POSITION. In Pyxel the image is a tuple with the coordinates of
         the image in the image bank.The tuple is (image_bank, starting_x,
         starting_y, horizontal_size, vertical_size)
        """
        if self.__POSITION == "upper":
            result = ASSETS["chef1_front"]
        else:
            result = ASSETS["chef2_front"]
        return result