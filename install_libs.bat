@echo off
echo Установка необходимых библиотек...

python -m pip install --upgrade pip

python -m pip install pygame Pillow numpy

echo Установка завершена.
pause