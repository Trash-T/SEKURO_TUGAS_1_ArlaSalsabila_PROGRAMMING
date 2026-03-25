#include "core_mcu.hpp"
#include <iostream>
#include <string>

using namespace std;
// [TODO] : Implementasikan class core_mcu di file cpp ini
// [TIPS] : Gunakan CoreMCU::<nama methode> untuk mengimplementasikan methodenya

Core_MCU::Core_MCU(float cpu_clock, int memory, string os, string nama_device, int volt){
    this -> cpu_clock = cpu_clock;
    this -> memory = memory;
    this -> os = os;
    this -> nama_device = nama_device;
    this -> volt = volt;

    cout << "[Core_MCU] : MCU utama yang bernama " << this->nama_device << " telah dibuat" << endl;

    showSpek();
}

void Core_MCU::showSpek(){
    cout << "[SPEK DEVICE] : [NAMA_DEVICE]: "<< this->nama_device << " | [CPU Clock] : " << this->cpu_clock << " | [MEMORY] : " << this->memory << " | [OS] : " << this->os << endl;
}

Core_MCU::~Core_MCU(){
    cout << "[Core_MCU] : MCU utama yang bernama " << this->nama_device << " telah dihapus" << endl;
}

void Core_MCU::nambah_volt(int penambahan_voltase){
    this->volt += penambahan_voltase;
    cout << "[Core_MCU] : MCU utama yang bernama " << this->nama_device << " Telah ditambah voltasenya menjadi = " << this->volt << endl;
}

void Core_MCU::ganti_os(string new_os){
    this-> os = new_os;
    cout << "[Core MCU] : MCU utama yang bernama " << this->nama_device << " Telah diganti OS nya menjadi = " << this->os << endl;
}

string Core_MCU::get_os(){
    return this->os;
}