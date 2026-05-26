| Resolution | Frame Skip      | Average FPS | Min FPS | Max FPS | Accuracy Impact                                                         |
| ---------- | --------------- | ----------- | ------- | ------- | ----------------------------------------------------------------------- |
| 640×640    | Every frame     | 12.77       | 3.48    | 14.02   | Best detection quality, more accurate small object detection            |
| 640×640    | Every 2nd frame | 12.51       | 1.88    | 14.62   | Slightly lower temporal accuracy, fewer processed frames                |
| 416×416    | Every frame     | 11.59       | 3.66    | 14.34   | Minor reduction in detection quality, acceptable performance            |
| 416×416    | Every 2nd frame | 11.92       | 1.23    | 13.77   | Balanced performance with moderate accuracy loss                        |
| 320×320    | Every frame     | 11.72       | 0.09    | 13.07   | More missed detections and class confusion in crowded scenes            |
| 320×320    | Every 2nd frame | 12.03       | 6.09    | 13.09   | Lowest computational load but noticeable reduction in detection quality |
