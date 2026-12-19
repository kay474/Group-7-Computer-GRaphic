
# Task 6: Pseudocode

**Project:** Monthly Rainfall Plotting Program  
**Course:** COME5101 – Computer Graphics Systems  
**Dataset:** Bamenda Monthly Rainfall

## 1. Main Algorithm

```text
ALGORITHM Main

    BEGIN
        READ rainfall data from CSV file

        CREATE drawing canvas
        CREATE image drawing object

        DRAW horizontal and vertical axes
        DRAW grid lines and tick marks

        FOR each month
            CONVERT rainfall data coordinates
            TO viewport coordinates

            DRAW a pattern-filled bar
        END FOR

        FOR each pair of consecutive months
            APPLY Cohen-Sutherland line clipping

            IF line is inside or intersects the plot window THEN
                CONVERT clipped endpoints to viewport coordinates
                DRAW dashed line using Bresenham's algorithm
            END IF
        END FOR

        FOR each monthly rainfall point
            APPLY point clipping

            IF point is inside the plot window THEN
                CONVERT point to viewport coordinates
                DRAW point marker
            END IF
        END FOR

        DRAW chart title
        DRAW axis labels
        DRAW month labels
        DRAW legend

        SAVE chart as PNG image
    END
```

## 2. Data Reading Algorithm

```text
ALGORITHM ReadRainfallData(filename)

    BEGIN
        OPEN CSV file
        INITIALIZE empty month list
        INITIALIZE empty rainfall list

        FOR each row in CSV file
            READ month name
            READ rainfall value

            VALIDATE month name and rainfall value

            APPEND month name to month list
            APPEND rainfall value to rainfall list
        END FOR

        CHECK that exactly 12 records were read

        RETURN month list and rainfall list
    END
```

## 3. Window-to-Viewport Transformation

```text
ALGORITHM MapToViewport(x, y)

    BEGIN
        CALCULATE horizontal scale factor

        sx = (viewport_x_max - viewport_x_min)
             / (world_x_max - world_x_min)

        CALCULATE vertical scale factor

        sy = (viewport_y_max - viewport_y_min)
             / (world_y_max - world_y_min)

        CALCULATE viewport x coordinate

        xv = viewport_x_min + (x - world_x_min) * sx

        CALCULATE viewport y coordinate

        yv = viewport_y_min + (y - world_y_min) * sy

        ROUND xv and yv to pixel coordinates

        RETURN xv, yv
    END
```

## 4. Pattern-Filled Bar Algorithm

```text
ALGORITHM DrawBars(rainfall)

    BEGIN
        SET bar width

        FOR each rainfall value
            DETERMINE month position
            TRANSFORM month position and rainfall value
            INTO viewport coordinates

            CALCULATE left and right bar boundaries
            DRAW bar outline

            DRAW diagonal hatch lines inside the bar
        END FOR
    END
```

## 5. Line Graph and Clipping Algorithm

```text
ALGORITHM DrawLineGraph(rainfall)

    BEGIN
        FOR each pair of consecutive rainfall values
            FORM a line segment

            APPLY Cohen-Sutherland clipping

            IF clipped segment exists THEN
                TRANSFORM clipped endpoints
                INTO viewport coordinates

                DRAW dashed line using Bresenham's algorithm
            END IF
        END FOR
    END
```

## 6. Point Marker Algorithm

```text
ALGORITHM DrawMarkers(rainfall)

    BEGIN
        FOR each monthly rainfall value
            DETERMINE its data coordinates

            APPLY point clipping

            IF point is inside the clipping window THEN
                TRANSFORM point into viewport coordinates
                DRAW a square marker
            END IF
        END FOR
    END
```

## 7. Saving the Chart

```text
ALGORITHM SaveChart

    BEGIN
        CREATE output directory if it does not exist

        SAVE completed canvas as PNG image

        DISPLAY success message and output location
    END
```
