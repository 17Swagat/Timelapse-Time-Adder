import cv2
import datetime
import numpy as np

def add_time_to_video(video_path, start_time, end_time, output_path):
    # Define the video capture object
    cap = cv2.VideoCapture(video_path)
    
    # Check if video file was opened successfully
    if not cap.isOpened():
        print("Error opening video file")
        return
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    # Parse start and end times (assuming same date initially)
    base_date = datetime.datetime.now().date()
    start_time_dt = datetime.datetime.strptime(f"{base_date} {start_time}", "%Y-%m-%d %I:%M %p")
    end_time_dt = datetime.datetime.strptime(f"{base_date} {end_time}", "%Y-%m-%d %I:%M %p")
    
    # Adjust end_time if it crosses midnight
    if end_time_dt < start_time_dt:
        end_time_dt += datetime.timedelta(days=1)
    
    # Calculate total duration in minutes
    duration_seconds = (end_time_dt - start_time_dt).total_seconds()
    total_minutes = int(duration_seconds // 60) + (1 if duration_seconds % 60 > 0 else 0)
    
    # Calculate frames per minute to distribute time evenly
    if total_minutes > 0:
        frames_per_minute = total_frames / total_minutes
    else:
        frames_per_minute = total_frames  # Handle case where duration is less than a minute
    
    # Iterate through video frames
    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Calculate current minute based on frame count
        current_minute = min(int(frame_count // frames_per_minute), total_minutes)
        
        # Calculate current time to display
        if frame_count == total_frames - 1:
            # Ensure the last frame shows the exact end time
            current_time = end_time_dt
        else:
            current_time = start_time_dt + datetime.timedelta(minutes=current_minute)
        
        current_time_str = current_time.strftime("%I:%M %p")
        
        # Add time text to the frame (with black background for visibility)
        timestamp_xy_location = (width - 280, 50)
        fontsize = 2.5
        fontstyle = cv2.FONT_HERSHEY_COMPLEX_SMALL #cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, current_time_str, 
                    timestamp_xy_location,fontstyle, fontsize, 
                    (0, 0, 0), 5, cv2.LINE_AA)
        cv2.putText(frame, current_time_str, 
                    timestamp_xy_location, fontstyle, fontsize, 
                    (255, 255, 255), 1, cv2.LINE_AA)
        
        # Write the frame to the output video
        out.write(frame)
        
        frame_count += 1
    
    # Release resources
    cap.release()
    out.release()

# Example usage
if __name__ == "__main__":
    video_path = "./assets/video_01.mp4"
    start_time = "8:00 PM"
    end_time = "11:30 PM"
    output_path = "output.mp4"
    
    add_time_to_video(video_path, start_time, end_time, output_path)