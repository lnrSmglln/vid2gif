import os
import argparse
from moviepy import VideoFileClip


def check_pathes(input_path, output_path):
    if not os.path.isfile(input_path):
        raise Exception(f"Input path {input_path} does not exist or is not a file")
    
    if not os.path.isdir(os.path.dirname(output_path)):
        raise Exception(f"Output path {output_path} does not exist or is not in a existing directory")
    

def convert_video_to_gif(input_path, output_path):
    video = VideoFileClip(input_path)
    video.write_gif(output_path)
    video.close()


def main():
    parser = argparse.ArgumentParser(description="A script to demonstrate argparse.")

    parser.add_argument("--input_path", type=str, help="Path to the input video", required=True)
    parser.add_argument("--output_path", type=str, default=None, help="Path to the output GIF")

    args = parser.parse_args()

    input_path = os.path.abspath(args.input_path)
    output_path = args.output_path if args.output_path != None else os.path.splitext(input_path)[0] + ".gif"

    check_pathes(input_path, output_path)
    
    convert_video_to_gif(input_path, output_path)


if __name__ == '__main__':
    main()