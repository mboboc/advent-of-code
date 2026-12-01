use std::fs::read_to_string;
use std::collections::HashMap;
use std::cmp::Reverse;

fn read_lines(filename: &str) -> Vec<String> {
    read_to_string(filename)
    .unwrap()
    .lines()
    .map(String::from)
    .collect()
}

fn aoc1() {
    let mut hash_map = HashMap::new();
    let lines = read_lines("inputs/2026_input_aoc_1.txt");
    
    for line in lines {
        *hash_map.entry(line).or_insert(0) += 1;
    }

    let mut items: Vec<_> = hash_map.iter().collect();
    items.sort_by_key(|&(_, v) | Reverse(*v));

    let mut result = 1;
    for (line, count) in items.iter().take(3) {
        println!("{line}: {count}");
        result *=  line.parse::<i64>().unwrap()
    }
    println!("{result}")
}

fn aoc2() {
    let mut hash_map = HashMap::new();
    let lines = read_lines("inputs/2026_input_aoc_1.txt");
    
    for line in lines {
        *hash_map.entry(line).or_insert(0) += 1;
    }

    let mut items: Vec<_> = hash_map.iter().collect();
    items.sort_by_key(|&(_, v)| *v);

    let mut result = 1;
    for (line, count) in items.iter().take(3) {
        println!("{line}: {count}");
        result *=  line.parse::<i64>().unwrap()
    }
    println!("{result}")
}

fn main() {
    aoc1();
    aoc2();
}