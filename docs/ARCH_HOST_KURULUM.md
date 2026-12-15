# Arch Linux Host Kurulumu (VM_REDROID_KURULUM.md için ek)

`VM_REDROID_KURULUM.md` Ubuntu host için yazılmıştır. Bu dosya yalnızca **host tarafında** farklı olan adımları verir;
VM'in içi (Ubuntu Server 24.04, `binder_linux`, Docker, Redroid; rehberin 6. bölümü) aynen geçerlidir.

Referans host: Arch Linux, 15 GiB RAM, 8 iş parçacığı, tek `/` bölümü (~435 GB boş).

## 1. Paketler (rehberin 1. bölümü yerine)

```bash
sudo pacman -S --needed qemu-full libvirt virt-install virt-manager virt-viewer \
  dnsmasq iptables-nft android-tools scrcpy rsync openssh uv
sudo systemctl enable --now libvirtd
sudo usermod -aG libvirt,kvm "$USER"     # sonra oturumu kapatıp açın
```

> `iptables` ile çakışma uyarısı çıkarsa `iptables-nft`'yi onaylayın (libvirt NAT ağı için gerekir).

## 2. Depolama (rehberin 2. bölümü yerine)

Tek `/` bölümünde yer sorunu olmadığından ACL / özel havuz gerekmez. VM diski libvirt'in varsayılan
`/var/lib/libvirt/images/` klasörüne konur:

```bash
sudo virsh net-autostart default && sudo virsh net-start default
```

## 3. Python ortamı (rehberin 3. bölümü yerine)

Sistem Python'u 3.14'tür; `androguard`, `shap`, `xgboost` için **Python 3.12** kullanılır:

```bash
cd <proje-klasörü>
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

## 4. İzole ağ

Rehberin 4. bölümü aynen uygulanır (`virsh` komutlarının başına `sudo` ekleyin veya `libvirt` grubunda
`virsh -c qemu:///system` kullanın).

## 5. VM oluşturma (rehberin 5.2 bölümü yerine)

8 iş parçacıklı hostta hosta 2 çekirdek bırakılır:

```bash
sudo virt-install \
  --name redroid-sandbox \
  --vcpus 6 \
  --memory 10240 \
  --os-variant ubuntu24.04 \
  --disk path=/var/lib/libvirt/images/redroid-sandbox.qcow2,size=60,format=qcow2,bus=virtio \
  --cdrom /var/lib/libvirt/images/ubuntu-24.04.x-live-server-amd64.iso \
  --network network=default,model=virtio \
  --graphics vnc,listen=127.0.0.1 \
  --noautoconsole
```

> `--os-variant ubuntu24.04` tanınmazsa `osinfo-query os | grep ubuntu` ile en yakın sürümü seçin (ör. `ubuntu22.04`).

ISO'yu indirip `/var/lib/libvirt/images/` içine `sudo` ile kopyalayın. Kurulumda **OpenSSH Server**'ı işaretleyin ve
VM kullanıcı adını not edin (`run_vm_dynamic.sh` varsayılan olarak host kullanıcı adınızı kullanır; farklıysa
`--vm-user` veya `VM_USER=...` verin).

Kurulumdan sonra host → VM parolasız SSH:

```bash
ssh-keygen -t ed25519            # anahtar yoksa
ssh-copy-id <vm-kullanıcı>@<vm-ip>
```

## 6. Paralellik

VM'e 10 GB RAM / 6 vCPU verildiğinde Redroid container başına ~0,9 GB RAM ölçülmüştür (pilot koşum).
Önerilen: `--workers 6`.
