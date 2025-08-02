@echo off

call .\webenv\Scripts\activate

set folder_name=folder_11
set frame_time=0:25

python image_create.py %folder_name% %frame_time%
python code_create.py %folder_name%

pause
