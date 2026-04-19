#include <iostream>
#include <vector>
#include <sstream>
#include <map>
using namespace std;

struct MNTEntry {
    string name;
    int mdtIndex;
};

vector<MNTEntry> MNT;
vector<string> MDT;
vector<string> PLA;

// Expand macro
void expandMacro(string macroName, vector<string> actualArgs) {

    int index = -1;

    // Find macro in MNT
    for (auto m : MNT) {
        if (m.name == macroName) {
            index = m.mdtIndex;
            break;
        }
    }

    if (index == -1) {
        cout << "Macro not found!\n";
        return;
    }

    cout << "\n--- Expanded Code ---\n";

    for (int i = index + 1; i < MDT.size(); i++) {

        if (MDT[i] == "MEND")
            break;

        string line = MDT[i];

        // Replace parameters
        for (int j = 0; j < PLA.size(); j++) {

            size_t pos = line.find(PLA[j]);
            if (pos != string::npos) {
                line.replace(pos, PLA[j].length(), actualArgs[j]);
            }
        }

        cout << line << endl;
    }
}

int main() {

    // Simulating Pass-1 data
    MNT.push_back({"RDBUFF", 0});

    PLA = {"&LINDEX", "&BUFADR", "&BUFLTH"};

    MDT = {
        "RDBUFF &LINDEX &BUFADR &BUFLTH",
        "CLEAR X",
        "CLEAR A",
        "LDT #4096",
        "MEND"
    };

    // Macro call
    vector<string> args = {"F1", "BUFFER", "LENGTH"};

    expandMacro("RDBUFF", args);

    return 0;
}