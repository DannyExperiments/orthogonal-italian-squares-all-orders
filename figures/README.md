# Worked order-15 example

The animated [signed plane intersections](guide.gif) are calculated directly from the two completed cubes in the exact verifier. The board coordinates run from 1 to 15. Color and stem direction indicate the signed product of the two coefficients at a cell. A shared hole of order five occupies the corner. The vertical dimension in this illustration represents the contribution +1 or −1; it is distinct from the symbol-plane index.

For planes 1 and 2, the only nonzero local products are +1 at (2,2), −1 at (3,3) and +1 at (5,4). For planes 1 and 6 only (11,6) contributes, with +1. The first case requires signed orthogonality of the filling. The second uses the ordinary exterior.

Download [the interactive view](explore.html) and open it in any browser to rotate the board and switch between plane pairs. It runs offline. [Exact coordinates](scenes.json) in the data file use zero-based indices. [The generator](generate.py) regenerates the GIF using Pillow 10.1 or later. All proof and certificate replays use only the Python standard library and the indicated Lean toolchain.
