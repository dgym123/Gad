"""
Sistema de gestión de proxies para Instagram Bot
Maneja descarga, almacenamiento y rotación de proxies con contador de uso
"""

import requests
import json
import os
from typing import List, Dict, Optional

class ProxyManager:
    def __init__(self, storage_file='proxies_data.json'):
        self.storage_file = storage_file
        self.proxies = []
        self.load_proxies()
    
    def load_proxies(self):
        """Cargar proxies desde archivo de almacenamiento"""
        try:
            if os.path.exists(self.storage_file):
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.proxies = data.get('proxies', [])
        except:
            self.proxies = []
    
    def save_proxies(self):
        """Guardar proxies en archivo de almacenamiento"""
        try:
            data = {'proxies': self.proxies}
            with open(self.storage_file, 'w') as f:
                json.dump(data, f, indent=2)
        except:
            pass
    
    def download_proxies_from_url(self, url: str) -> List[Dict]:
        """Descargar proxies desde URL de webshare.io"""
        try:
            response = requests.get(url, timeout=30)
            if response.ok:
                proxies_text = response.text.strip()
                if not proxies_text:
                    return []
                
                proxy_lines = proxies_text.split('\n')
                parsed_proxies = []
                
                for line in proxy_lines:
                    line = line.strip()
                    if line and ':' in line:
                        try:
                            parts = line.split(':')
                            if len(parts) == 4:
                                ip, port, username, password = parts
                                proxy_data = {
                                    "ip": ip.strip(),
                                    "port": port.strip(), 
                                    "username": username.strip(),
                                    "password": password.strip(),
                                    "usage_count": 0,
                                    "max_usage": 5
                                }
                                parsed_proxies.append(proxy_data)
                        except:
                            continue
                
                return parsed_proxies
            else:
                return []
        except:
            return []
    
    def add_proxies_from_urls(self, urls: List[str]) -> Dict:
        """Agregar proxies desde múltiples URLs"""
        total_added = 0
        failed_urls = []
        
        for url in urls:
            url = url.strip()
            if not url:
                continue
                
            new_proxies = self.download_proxies_from_url(url)
            if new_proxies:
                # Evitar duplicados por IP
                existing_ips = {p['ip'] for p in self.proxies}
                for proxy in new_proxies:
                    if proxy['ip'] not in existing_ips:
                        self.proxies.append(proxy)
                        total_added += 1
                        existing_ips.add(proxy['ip'])
            else:
                failed_urls.append(url)
        
        self.save_proxies()
        
        return {
            'total_added': total_added,
            'failed_urls': failed_urls,
            'total_proxies': len(self.proxies),
            'available_proxies': len([p for p in self.proxies if p['usage_count'] < p['max_usage']])
        }
    
    def get_next_proxy(self) -> Optional[Dict]:
        """Obtener el siguiente proxy disponible"""
        available_proxies = [p for p in self.proxies if p['usage_count'] < p['max_usage']]
        
        if not available_proxies:
            return None
        
        # Retornar el proxy con menor uso
        return min(available_proxies, key=lambda x: x['usage_count'])
    
    def use_proxy(self, proxy_ip: str) -> bool:
        """Marcar proxy como usado y eliminar si alcanza límite"""
        for i, proxy in enumerate(self.proxies):
            if proxy['ip'] == proxy_ip:
                proxy['usage_count'] += 1
                
                # Eliminar proxy si alcanza el límite de uso
                if proxy['usage_count'] >= proxy['max_usage']:
                    self.proxies.pop(i)
                
                self.save_proxies()
                return True
        return False
    
    def get_proxy_stats(self) -> Dict:
        """Obtener estadísticas de proxies"""
        total = len(self.proxies)
        available = len([p for p in self.proxies if p['usage_count'] < p['max_usage']])
        
        return {
            'total_proxies': total,
            'available_proxies': available,
            'used_proxies': total - available
        }
    
    def clear_all_proxies(self):
        """Limpiar todos los proxies"""
        self.proxies = []
        self.save_proxies()
    
    def format_proxy_for_playwright(self, proxy: Dict) -> Dict:
        """Formatear proxy para uso con Playwright"""
        return {
            'server': f'http://{proxy["ip"]}:{proxy["port"]}',
            'username': proxy['username'],
            'password': proxy['password']
        }