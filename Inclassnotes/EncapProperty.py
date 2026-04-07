class Circle:
    def __init__(self, radius:float) ->None:
        self._radius = radius
    def _get_radius(self) -> float:
        return self._radius
    def _set_radius(self, value) ->None:
        self._radius = value
    r = property(fget = _get_radius)
    def _del_radius(self) ->None:
        del self.r

def main() -> None:
    



if __name__ == "__main__":
    main()