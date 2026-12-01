# Layout
class Layout:
    def __init__(self):
        self._type = 'NONE'
    
    def __str__(self):
        return f"Layout(type = '{self._type})'"


# FreeLayout
class FreeLayout(Layout):
    def __init__(self):
        super().__init__()
        self._type = 'FREE'


# GridLayout
class GridLayout(Layout):
    def __init__(self, dims):
        super().__init__()
        self._type = 'GRID'
        self.dims = dims
        # Check dimension formatting
        if len(self.dims) != 2:
            raise ValueError('Grid layout dimensions should be a tuple of length 2.')
        if self.dims[0] < 1 or self.dims[1] < 1:
            raise ValueError('Grid layout should be given dimensions with values greater than 0.')


# CenteredLayout
class CenteredLayout(Layout):
    def __init__(self):
        super().__init__()
        self._type = 'CENTERED'
