# line-uniq

Remove repeated lines anywhere in a stream without sorting it. Requires Python 3.8+ only.

~~~sh
printf 'Blue\nGreen\nblue\n' | python3 unique.py -i
# Blue
# Green
python3 unique.py --test
~~~

Use **-i** for Unicode case folding and **-t** to ignore surrounding whitespace. Combine them with **-it**. The first spelling and spacing are preserved. Each output line ends with a newline.

Input is read one line at a time. Memory grows with the number and size of distinct keys.
