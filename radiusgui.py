from breezypythongui import EasyFrame
import math

class CircleArea(EasyFrame):
    """Computes the area or the radius of a circle."""

    def __init__(self):
        # Set up the window
        EasyFrame.__init__(self, title="Circle Area or Radius")

        # Label and field for the radius
        self.addLabel(text="Radius", row=0, column=0)
        self.radiusField = self.addFloatField(value=0.0, row=1, column=0)

        # Label and field for the area
        self.addLabel(text="Area", row=0, column=1)
        self.areaField = self.addFloatField(value=0.0, row=1, column=1)

        # Radius to Area button
        self.addButton(text=">>", row=2, column=0,
                       command=self.computeArea)

        # Area to Radius button
        self.addButton(text="<<", row=2, column=1,
                       command=self.computeRadius)

    # Event handler for area calculation
    def computeArea(self):
        radius = self.radiusField.getNumber()
        area = math.pi * radius ** 2
        self.areaField.setNumber(area)

    # Event handler for radius calculation
    def computeRadius(self):
        area = self.areaField.getNumber()
        radius = math.sqrt(area / math.pi)
        self.radiusField.setNumber(radius)

# Instantiate and start the GUI
CircleArea().mainloop()
