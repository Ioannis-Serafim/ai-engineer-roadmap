import argparse

from fetcher import get_coordinates, get_weather

parser = argparse.ArgumentParser(
    prog = 'CLI-Wetter & News-Aggregator',
    description = 'Returns news and weather information, based on city given in CLI'
)

parser.add_argument(
    '-c', '--city',
    help="city which's information you want",
    required=True
)
parser.add_argument(
    '-s', '--start-date',
    help="Format YYYY-MM-DD",
    default=2026-12-21
)
parser.add_argument(
    '-e', '--end-date',
    help="Format YYYY-MM-DD",
    default=2026-12-22
)
parser.add_argument(
    '-h', '--hourly',
    default="temperature_2m"
)
parser.add_argument('-r', '--rain', type=bool)

args = parser.parse_args()

city_coords = get_coordinates(args.city)

get_weather(city_coords[0], city_coords[1], args.temperature)