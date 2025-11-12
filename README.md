# cse2102-fall25-Team01
# TrelloLink:https:trellocominviteb68cae075ef1fd2deefc22b66ATTIfb7192483a5593972710165c50043870133664A3/my-first-board
# Levin Mathew LGM19004 
# Nebraas Sattar NAS21019
# Arelys Ballestas amb22048
# basil ALrawabdeh bwa21001

# Link to our prototype:
# https://www.figma.com/design/r1gwvrhNudXgjS4AMHFrRs/Cse-2102-Group-Project?node-id=0-1&t=uM4CLGWAC2S1BS9G-1


To run both containers:
- frontend
    docker build -t frontend-image ./frontend
    docker run -p 5173:5173 frontend-image
- backend
    docker build -t backend-image ./backend
    docker run -p 5000:5000 backend-image

It helped when I opened up another bash termial, to run the backend container. So one terminal has the frontend container running and thr second terminal has the backend container running.