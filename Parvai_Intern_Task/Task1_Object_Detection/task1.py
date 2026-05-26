import cv2
import time
from collections import Counter
from ultralytics import YOLO
model = YOLO("yolov8n.pt")

video_path = "inputvd.mp4"

resolutions = [640, 416, 320]
frame_skips = [1, 2]
results_table = []

for resolution in resolutions:
    for skip in frame_skips:

        print(f"Testing Resolution: {resolution}")
        print(f"Frame Skip: Every {skip} frame")

        cap = cv2.VideoCapture(video_path)

        original_fps = cap.get(cv2.CAP_PROP_FPS)

        if original_fps == 0:
            original_fps = 30

        frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        output_name = f"outputs/output_{resolution}_skip{skip}.avi"

        fourcc = cv2.VideoWriter_fourcc(*'XVID')

        out = cv2.VideoWriter(
            output_name,
            fourcc,
            original_fps,
            (frame_width, frame_height)
        )

        frame_count = 0

        fps_values = []

        class_counter = Counter()

        while True:

            success, frame = cap.read()

            if not success:
                break

            frame_count += 1

            if frame_count % skip != 0:
                continue

            resized_frame = cv2.resize(frame, (resolution, resolution))

            start_time = time.time()

            results = model(resized_frame)

            end_time = time.time()

            inference_time = end_time - start_time
            fps = 1 / inference_time

            fps_values.append(fps)

            result = results[0]

            for box in result.boxes:
                class_id = int(box.cls[0])
                class_name = model.names[class_id]
                class_counter[class_name] += 1

            annotated_frame = result.plot()

            annotated_frame = cv2.resize( #resizing it back to ori forma
                annotated_frame,
                (frame_width, frame_height)
            )

            out.write(annotated_frame)

            print(f"Processed frame: {frame_count} | FPS: {fps:.2f}")

        cap.release()
        out.release()

        avg_fps = sum(fps_values) / len(fps_values)
        min_fps = min(fps_values)
        max_fps = max(fps_values)

        top_classes = class_counter.most_common(5)

        results_table.append({ 
            "Resolution": resolution,
            "Frame Skip": skip,
            "Average FPS": round(avg_fps, 2),
            "Min FPS": round(min_fps, 2),
            "Max FPS": round(max_fps, 2),
            "Top Classes": top_classes
        })

        print("\n RESULT")
        print(f"Resolution: {resolution}")
        print(f"Frame Skip: {skip}")
        print(f"Average FPS: {avg_fps:.2f}")
        print(f"Min FPS: {min_fps:.2f}")
        print(f"Max FPS: {max_fps:.2f}")
        print(f"Top 5 Classes: {top_classes}")
print("\n\n FINAL RESULT")

for result in results_table:

    print("\n ************************")
    print(f"Resolution: {result['Resolution']}")
    print(f"Frame Skip: {result['Frame Skip']}")
    print(f"Average FPS: {result['Average FPS']}")
    print(f"Min FPS: {result['Min FPS']}")
    print(f"Max FPS: {result['Max FPS']}")
    print(f"Top Classes: {result['Top Classes']}")