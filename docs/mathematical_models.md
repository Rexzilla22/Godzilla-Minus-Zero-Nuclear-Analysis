# Mathematical Models

## 1. Nuclear Energy Conversion

Historical nuclear explosive yields are commonly expressed in kilotons of TNT.

The conversion to joules is:

\[
E = Y \times 4.184 \times 10^{12}
\]

Where:
- \(E\) = energy in joules.
- \(Y\) = explosive yield in kilotons of TNT.
- \(4.184 \times 10^{12}\) = joules per kiloton of TNT.

This formula will be used for historical nuclear data only. It will not be used to claim an actual energy output for Godzilla.

## 2. Atomic Breath Duration

The duration of an observed atomic breath event is:

\[
t = t_{\text{end}} - t_{\text{start}}
\]

Where:
- \(t\) = duration in seconds.
- \(t_{\text{start}}\) = start time.
- \(t_{\text{end}}\) = end time.

For frame-based measurements:

\[
t = \frac{F_{\text{end}}-F_{\text{start}}}{FPS}
\]

Where \(FPS\) is the video frame rate.

## 3. Visual Beam Area

The visible beam area can be estimated using image segmentation:

\[
A = \sum_{x=1}^{W}\sum_{y=1}^{H}M(x,y)
\]

Where:
- \(A\) = segmented beam area in pixels.
- \(W\) = image width.
- \(H\) = image height.
- \(M(x,y)\) = 1 if a pixel belongs to the beam and 0 otherwise.

## 4. Affected Screen Area

\[
P = \frac{A_{\text{affected}}}{A_{\text{frame}}}\times100
\]

Where:
- \(P\) = affected screen area in percent.
- \(A_{\text{affected}}\) = visually affected pixels.
- \(A_{\text{frame}}\) = total frame pixels.

This measures visual coverage, not real-world destruction.

## 5. Average Image Brightness

For RGB images, approximate luminance can be calculated as:

\[
L = 0.2126R + 0.7152G + 0.0722B
\]

Where:
- \(R\) = red channel intensity.
- \(G\) = green channel intensity.
- \(B\) = blue channel intensity.
- \(L\) = approximate luminance.

This formula assumes linear RGB values. If the image uses standard sRGB values, the channels should first be linearised for physically meaningful luminance calculations.

For grayscale images, brightness can be calculated using the grayscale pixel intensity.

## 6. Pearson Correlation

To investigate