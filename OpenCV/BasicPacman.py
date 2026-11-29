import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import cv2
import numpy as np

# Canvas dimensions
WIDTH, HEIGHT = 400, 400
RADIUS = 80
PACMAN_COLOR = (0, 215, 255)  

x = WIDTH // 2
y = HEIGHT // 2
velocity = 4
vel=3.9
frame_count = 0
a=380
b=y
rad=4


while True:
    canvas = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    # Calculate mouth angle
    mouth_half_angle = int(abs(np.sin(frame_count * 0.15)) * 45)
    start_angle = mouth_half_angle
    end_angle = 360 - mouth_half_angle

    # Move at a constant speed and wrap around the screen
    x = int((x + velocity) % (WIDTH + RADIUS * 2))
    draw_x = x-RADIUS # Allows smooth entry/exit at screen edges
    center = (draw_x, y)
    print(draw_x)
    a=int((a + vel) % (WIDTH + RADIUS* 2))
    drawa=a-RADIUS
    cntr=(drawa,b)
    #print(x)
    # Draw Pac-Man body
    cv2.ellipse(
        canvas,
        center,
        (RADIUS, RADIUS),
        angle=0,
        startAngle=start_angle,
        endAngle=end_angle,
        color=PACMAN_COLOR,
        thickness=-1
    )

    # Draw Pac-Man eye
    eye_center = (center[0] + 15, center[1] - 40)
    cv2.circle(canvas, eye_center, 8, (0, 0, 0), thickness=-1)
    if((draw_x+RADIUS)-drawa<0):
        cv2.circle(canvas,cntr,rad,(255,255,255),thickness=-1)
    cv2.imshow("Classic Pac-Man Animation", canvas)

    frame_count += 1
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
