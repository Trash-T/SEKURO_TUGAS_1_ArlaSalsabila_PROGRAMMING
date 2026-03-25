#include <iostream>
#include <vector>
#include <map>

using namespace std;

int main(){
    int n;
    int count = 0;
    
    cin >> n;

    vector<long long> x(n);
    vector<int> c(n);

    for (int i = 0; i < n; i++)
    {
        cin >> x[i];
    }
    for (int i = 0; i < n; i++)
    {
        cin >> c[i];
    }

    map<long long, vector<int>> paket;
    for (int i = 0; i < n; i++)
    {
        paket[x[i]].push_back(c[i]);
    }

    map<int, bool> memoriRobot;

    for (auto const& [posisi_x, daftarKategori] : paket)
    {
        for (int kategori : daftarKategori)
        {
            if (memoriRobot.find(kategori) == memoriRobot.end())
            {
                memoriRobot[kategori] = true;
                count ++;
            }
        }   
    }

    cout << count << endl;

    return 0;
}