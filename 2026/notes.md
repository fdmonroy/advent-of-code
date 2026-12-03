# Advent of Code 2026

## Day 1

Time to save Christmas! 6 different unique IDs. Each is a type of thing. From the list, find the 3 most frequent IDs, and the 3 least frequent IDs.

A heapify operation converts an unordered array into a heap. If the frequencies are retrieved (e.g., with a Counter), 3 heap pop operations are sufficient to obtain the request info.

TC: O(n) for Counter, O(k log n), where k=3, for heap. SC: O(n).

## Day 2

### Part 1

In the field of hopes and dreams, how far will Mettaton go? Ok buddy.

Think of waypoints like piano keys. CDEFGAB ~= roygbv. Just how there are 7 keys from C -> C, there is a distance of 6 between r -> r.

A simple linear pass through the input, with a handy waypoint-to-relative-position hashmap, should suffice.

E.g.: g -> o, which are relative positions 4 -> 2, absolute 4 -> 8 = 4.

If curr (4) >= next (2), jump = next - curr + 6. Else, jump = next - curr.

TC: O(n). SC: O(n), auxiliary O(1).

### Part 2

Rearrange the colors in the robot's program so that each color causes the robot to move as far as possible.

Naive approach is to sort the text characters by the "roygbv" order, which will require O(n log n). Optimized is simply counting character frequencies to know how many jumps can be made with:

- traverse(wp): (n - 1) * 6
- transition(wp1, wp2): same logic as part 1

TC: O(n). SC: O(n), auxiliary O(1).

## Day 3

Natural and artifical woods. Artificial can be spotted from patterns,
