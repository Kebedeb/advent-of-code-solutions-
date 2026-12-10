#include <algorithm>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>


// PS - It compiled and the answer was right so I am hoping this is correct. 
// I haven't touched C++ in a while. 
int main() {
    std::ifstream file("input.txt");
    if (!file) {
        std::cerr << "Could not open input.txt\n";
        return 1;
    }

    std::unordered_map<int, int> counts;
    int id;
    while (file >> id) {
        counts[id]++;
    }

    std::vector<std::pair<int, int>> items(counts.begin(), counts.end());

    std::sort(items.begin(), items.end(), [](const auto& a, const auto& b) {
        auto [id_a, count_a] = a;
        auto [id_b, count_b] = b;
        if (count_a != count_b) {
            return count_a < count_b;
        }
        return id_a < id_b;
    });

    if (items.size() < 3) {
        std::cerr << "Fewer than 3 unique IDs found.\n";
        return 1;
    }

    long long answer = static_cast<long long>(items[0].first) *
                       static_cast<long long>(items[1].first) *
                       static_cast<long long>(items[2].first);

    std::cout << answer << '\n';
    return 0;
}