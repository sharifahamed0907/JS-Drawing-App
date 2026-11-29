# Ex.No:07 JAVASCRIPT-BASED DRAWING APPLICATION
## Date: 29-11-2026
## AIM

To develop a JavaScript-based drawing application using HTML5 Canvas to draw shapes such as Line, Rectangle, and Circle.

## ALGORITHM

1. Create an HTML page.
2. Add a `<canvas>` element to create the drawing area.
3. Add a drop-down list to select the shape (Line, Rectangle, or Circle).
4. Obtain the canvas context using `getContext("2d")`.
5. Capture the starting coordinates when the mouse button is pressed (`mousedown`).
6. Capture the ending coordinates when the mouse button is released (`mouseup`).
7. Determine the selected shape from the drop-down list.
8. Draw the selected shape:
   - Use `moveTo()` and `lineTo()` for a line.
   - Use `strokeRect()` for a rectangle.
   - Use `arc()` for a circle.
9. Display the drawn shape on the canvas.

## PROGRAM
```
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Canvas Drawing Application</title>
  <style>
    body { font-family: Arial, sans-serif; text-align: center; margin-top: 20px; }
    canvas { border: 2px solid #333; background: #fff; cursor: crosshair; }
    select, button { padding: 6px 12px; font-size: 16px; margin: 10px 5px; }
  </style>
</head>
<body>
  <h2>JavaScript Drawing Application</h2>

  <label for="shape">Select Shape: </label>
  <select id="shape">
    <option value="line">Line</option>
    <option value="rectangle">Rectangle</option>
    <option value="circle">Circle</option>
  </select>
  <button id="clearBtn">Clear</button>
  <br>

  <canvas id="canvas" width="600" height="400"></canvas>

  <script>
    const canvas = document.getElementById("canvas");
    const ctx = canvas.getContext("2d");
    const shapeSelect = document.getElementById("shape");

    let startX = 0, startY = 0;

    function getPos(e) {
      const rect = canvas.getBoundingClientRect();
      return { x: e.clientX - rect.left, y: e.clientY - rect.top };
    }

    canvas.addEventListener("mousedown", function (e) {
      const pos = getPos(e);
      startX = pos.x;
      startY = pos.y;
    });

    canvas.addEventListener("mouseup", function (e) {
      const pos = getPos(e);
      const endX = pos.x, endY = pos.y;
      const shape = shapeSelect.value;

      ctx.strokeStyle = "blue";
      ctx.lineWidth = 2;
      ctx.beginPath();

      if (shape === "line") {
        ctx.moveTo(startX, startY);
        ctx.lineTo(endX, endY);
        ctx.stroke();
      } else if (shape === "rectangle") {
        ctx.strokeRect(startX, startY, endX - startX, endY - startY);
      } else if (shape === "circle") {
        const radius = Math.sqrt((endX - startX) ** 2 + (endY - startY) ** 2);
        ctx.arc(startX, startY, radius, 0, 2 * Math.PI);
        ctx.stroke();
      }
    });

    document.getElementById("clearBtn").addEventListener("click", function () {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
    });
  </script>
</body>
</html>
```

## OUTPUT

![alt text](<Screenshot 2026-11-29 110537.png>)

## RESULT

A JavaScript-based drawing application was successfully developed using HTML5 Canvas. The application enables users to draw Lines, Rectangles, and Circles interactively using mouse events.

