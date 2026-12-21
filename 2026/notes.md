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

Natural and artificial woods. Artificial can be spotted from patterns. Notes in tldraw.

| Wrong Approach (1st attempt)                                          | Optimal Approach                                                |
| --------------------------------------------------------------------- | --------------------------------------------------------------- |
| ![First try: rotating the grid around its center](assets/03-P2-1.svg) | ![Counting tilted squares via corner steps](assets/03-P2-2.svg) |

## Day 4

Broken barcodes to be reprinted. Barcodes consist of any of 6 colors `roygbv`. Every color in a print operation consumes one instruction. Every operation prints the same instructions / colors pattern until reaching a provided length. Illegible colors (?) are wildcards, and can hold any color. Goal is minimizing the number of instructions to reconstruct all the broken barcodes.

E.g.: `o??v???y` can be printed in five instructions (printed colors). `ovyvo` with length 7 works because the first full print operation prints `ovyvo`, and the second prints only `ovy` = `ovyvoovy`, which is a valid barcode equivalent to the original one.

First, I’ll use `abcdef` because it’s easier to work with.

If a broken barcode has the shape of a single color with wildcards (`??a??`), then that single color is the shortest instruction. For two distinct colors (`a??b?b`), the lower bound is 2 instructions. Thus, we should try such lower bound greedily, and increase only when the solutions with the lowest instructions have been discarded. That is, `ab` and `ba` first. A candidate barcode is discarded if `candidate[i] != broken[i] and broken[i] != “?”`.

The brute-force solution traverses and prunes a decision tree using only the unique colors in the broken barcode. Given that we are guaranteed an answer, using the provided positions can be reliable to prune branches. E.g.: in `r?vbr?r?`, since `barcode[2]=v` and `barcode[6]=r`, then `length != 4`. The efficient checks run first for non-wildcard colors within our minimal length, and only all pass, then for replacing wildcards. Worst case scenario is `roygbv`.

Given two fixed colors in a barcode input, like A at `i` and B at `j`, if `(j+1) % (i+1) == 0`, then length `i+1` is not a solution. Using this property, we can save every `i` into a candidate set of instructions, and compare every fixed color `j` against the previously selected `i`s. If incompatible, a new candidate solution is created with a new lowest `i` that enabled compatibility, thus reducing the length of the set and the instructions to follow.

| Wrong Approach (1st attempt)                                | Optimal Approach                                                   |
| ----------------------------------------------------------- | ------------------------------------------------------------------ |
| ![First try: divisor-based stamp check](assets/04-P1-1.svg) | ![Stacking strip rows of width P into columns](assets/04-P1-2.svg) |

## Day 5

Time to collect all the smoke. Ok nvm. Time to... microwave...? Ok. Time to backtrack.

## Day 6

Orthogonally connected lights in a grid. Edges are provided as an adjacency list of an undirected graph. When properly connected correctly, the grid will always one exact light ID in its center. Meaning that the grid always has a size of N x N, where N is odd. Assuming that the instruction manual contains an adjacency list entry of for every light in the grid, the size of the grid is N = sqrt(n), where n is the total number of unique IDs / entries in the list, and the center is at row and column with index (N//2, N//2).
