#!/usr/bin/env ruby

PATH_SEGMENT = "roygbv".freeze
PROGRAM = File.open("input.txt", 'r') { |f| f.read.chomp.gsub(%r{[^#{Regexp.escape(PATH_SEGMENT)}]}, '').freeze }
DEBUG = ARGV.include?("--debug")

def distance(program)
  distance = 0
  program.each_char.with_index do |step, i|
    pos_in_pattern = distance % PATH_SEGMENT.length
    path_forward = "#{PATH_SEGMENT[pos_in_pattern..-1]}#{PATH_SEGMENT}"

    distance_next = path_forward.index(step)
    distance_next = PATH_SEGMENT.length if distance_next.zero?
    distance += distance_next

    if DEBUG
      puts "#{path_forward}"
      puts "^ -> #{step} = #{distance_next} >> #{distance}"
    end
  end
  return distance
end


puts "distance: #{distance(PROGRAM)}"

