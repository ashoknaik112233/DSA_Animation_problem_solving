Cars drive along a one-lane road toward a finish line at mile `target`. A car can never pass another: when it catches up, it slows down and the two drive on together as a **fleet**.

Given `position[i]` and `speed[i]` of every car, return how many fleets arrive at the finish line. A car that catches a fleet exactly at the finish line joins it.

### Examples

**Example 1**
Input: `target = 20`, `position = [14, 0, 10, 6, 2]`, `speed = [2, 4, 2, 1, 5]`
Output: `3`
Why: arrival times are 3, 5, 5, 14, 3.6; the cars at 14 and 10 stay apart, the car at 2 catches the car at 6.

**Example 2**
Input: `target = 10`, `position = [4]`, `speed = [2]`
Output: `1`

**Example 3**
Input: `target = 12`, `position = [0, 6]`, `speed = [3, 1]`
Output: `1`
Why: the back car would arrive at time 4, the front car at time 6, so it catches up before the line.

### Constraints

- Up to 10⁵ cars at distinct positions below `target`; speeds are positive.
