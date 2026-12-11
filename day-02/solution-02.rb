#!/usr/bin/env ruby

require_relative './solution-01'

RAINBOW = 'roygbv'.freeze
INPUT_FILE = ARGV.include?('--short') ? 'input-short.txt' : 'input.txt'
PROGRAM_2 = File.open(INPUT_FILE, 'r') { |f| f.read.chomp.gsub(%r{[^#{Regexp.escape(RAINBOW)}]}, '').freeze }

MOVES = PROGRAM_2.chars.sort_by do |c|
  c == 'r' ? -10 : -RAINBOW.index(c)
end
#FIRST_MOVE = MOVES.delete_at(MOVES.each_index.min_by { |i| RAINBOW.index(MOVES[i]) })
puts "MOVES: #{MOVES}" if DEBUG
puts "distance: #{distance(MOVES.join)}"

#   orig: groovyyoyo
#   soln: rvgyyyoooo

