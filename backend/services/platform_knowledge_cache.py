"""
Platform Knowledge Cache
========================
Caches discovered platform information for faster access and reuse.
"""

import json
import os
import time
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
import hashlib
import pickle


@dataclass
class CachedPlatform:
    """Cached platform data"""
    platform_name: str
    platform_info: Dict[str, Any]
    classification: Dict[str, Any]
    extracted_api: Dict[str, Any]
    generated_code: Optional[str]
    discovery_timestamp: str
    expiry_timestamp: str
    quality_score: float
    access_count: int


class PlatformKnowledgeCache:
    """
    Caches discovered platform information to avoid repeated discovery
    """
    
    def __init__(self, cache_dir: str = "backend/cache"):
        self.cache_dir = cache_dir
        self.memory_cache: Dict[str, CachedPlatform] = {}
        self.cache_ttl_hours = 24 * 7  # 1 week default TTL
        
        # Create cache directory if it doesn't exist
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # Load existing cache
        self._load_cache()
    
    def get(self, platform_name: str) -> Optional[CachedPlatform]:
        """
        Get cached platform information
        """
        platform_key = self._get_platform_key(platform_name)
        
        # Check memory cache first
        if platform_key in self.memory_cache:
            cached = self.memory_cache[platform_key]
            
            # Check if expired
            if not self._is_expired(cached):
                # Update access count
                cached.access_count += 1
                self._save_platform_cache(cached)
                return cached
            else:
                # Remove expired entry
                self.remove(platform_name)
        
        # Check disk cache
        cached = self._load_platform_cache(platform_key)
        if cached and not self._is_expired(cached):
            # Load into memory cache
            self.memory_cache[platform_key] = cached
            cached.access_count += 1
            self._save_platform_cache(cached)
            return cached
        
        return None
    
    def set(self, 
            platform_name: str,
            platform_info: Dict[str, Any],
            classification: Dict[str, Any],
            extracted_api: Dict[str, Any],
            generated_code: Optional[str] = None,
            quality_score: float = 0.0) -> CachedPlatform:
        """
        Cache platform information
        """
        platform_key = self._get_platform_key(platform_name)
        
        # Create cached entry
        cached = CachedPlatform(
            platform_name=platform_name,
            platform_info=platform_info,
            classification=classification,
            extracted_api=extracted_api,
            generated_code=generated_code,
            discovery_timestamp=datetime.now().isoformat(),
            expiry_timestamp=(datetime.now() + timedelta(hours=self.cache_ttl_hours)).isoformat(),
            quality_score=quality_score,
            access_count=0
        )
        
        # Save to memory and disk
        self.memory_cache[platform_key] = cached
        self._save_platform_cache(cached)
        
        return cached
    
    def update_code(self, platform_name: str, generated_code: str) -> bool:
        """
        Update cached generated code for a platform
        """
        cached = self.get(platform_name)
        
        if cached:
            cached.generated_code = generated_code
            self._save_platform_cache(cached)
            return True
        
        return False
    
    def remove(self, platform_name: str) -> bool:
        """
        Remove platform from cache
        """
        platform_key = self._get_platform_key(platform_name)
        
        # Remove from memory cache
        if platform_key in self.memory_cache:
            del self.memory_cache[platform_key]
        
        # Remove from disk cache
        cache_file = self._get_cache_file_path(platform_key)
        if os.path.exists(cache_file):
            os.remove(cache_file)
            return True
        
        return False
    
    def list_cached_platforms(self) -> List[Dict[str, Any]]:
        """
        List all cached platforms
        """
        platforms = []
        
        # List all cache files
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                platform_key = filename.replace('.cache', '')
                cached = self._load_platform_cache(platform_key)
                
                if cached and not self._is_expired(cached):
                    platforms.append({
                        'name': cached.platform_name,
                        'discovery_time': cached.discovery_timestamp,
                        'expiry_time': cached.expiry_timestamp,
                        'quality_score': cached.quality_score,
                        'access_count': cached.access_count,
                        'has_code': cached.generated_code is not None
                    })
        
        # Sort by access count (most accessed first)
        platforms.sort(key=lambda x: x['access_count'], reverse=True)
        
        return platforms
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get cache statistics
        """
        cached_platforms = self.list_cached_platforms()
        
        total_size = 0
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                file_path = os.path.join(self.cache_dir, filename)
                total_size += os.path.getsize(file_path)
        
        return {
            'total_cached': len(cached_platforms),
            'memory_cached': len(self.memory_cache),
            'disk_size_mb': round(total_size / (1024 * 1024), 2),
            'most_accessed': cached_platforms[0] if cached_platforms else None,
            'average_quality': sum(p['quality_score'] for p in cached_platforms) / len(cached_platforms) if cached_platforms else 0,
            'cache_dir': self.cache_dir
        }
    
    def clear_expired(self) -> int:
        """
        Clear all expired cache entries
        """
        removed = 0
        
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                platform_key = filename.replace('.cache', '')
                cached = self._load_platform_cache(platform_key)
                
                if cached and self._is_expired(cached):
                    self.remove(cached.platform_name)
                    removed += 1
        
        return removed
    
    def clear_all(self) -> int:
        """
        Clear all cache
        """
        removed = 0
        
        # Clear memory cache
        self.memory_cache.clear()
        
        # Clear disk cache
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                file_path = os.path.join(self.cache_dir, filename)
                os.remove(file_path)
                removed += 1
        
        return removed
    
    def export_cache(self, export_path: str) -> bool:
        """
        Export cache to a file
        """
        try:
            all_cached = {}
            
            for filename in os.listdir(self.cache_dir):
                if filename.endswith('.cache'):
                    platform_key = filename.replace('.cache', '')
                    cached = self._load_platform_cache(platform_key)
                    
                    if cached:
                        all_cached[platform_key] = asdict(cached)
            
            with open(export_path, 'w') as f:
                json.dump(all_cached, f, indent=2, default=str)
            
            return True
            
        except Exception as e:
            print(f"Failed to export cache: {e}")
            return False
    
    def import_cache(self, import_path: str) -> int:
        """
        Import cache from a file
        """
        try:
            with open(import_path, 'r') as f:
                all_cached = json.load(f)
            
            imported = 0
            
            for platform_key, cached_dict in all_cached.items():
                cached = CachedPlatform(**cached_dict)
                
                # Save to cache
                self.memory_cache[platform_key] = cached
                self._save_platform_cache(cached)
                imported += 1
            
            return imported
            
        except Exception as e:
            print(f"Failed to import cache: {e}")
            return 0
    
    def _get_platform_key(self, platform_name: str) -> str:
        """
        Generate cache key for platform
        """
        return hashlib.md5(platform_name.lower().encode()).hexdigest()
    
    def _get_cache_file_path(self, platform_key: str) -> str:
        """
        Get cache file path
        """
        return os.path.join(self.cache_dir, f"{platform_key}.cache")
    
    def _save_platform_cache(self, cached: CachedPlatform) -> bool:
        """
        Save platform cache to disk
        """
        try:
            platform_key = self._get_platform_key(cached.platform_name)
            cache_file = self._get_cache_file_path(platform_key)
            
            with open(cache_file, 'wb') as f:
                pickle.dump(cached, f)
            
            return True
            
        except Exception as e:
            print(f"Failed to save cache: {e}")
            return False
    
    def _load_platform_cache(self, platform_key: str) -> Optional[CachedPlatform]:
        """
        Load platform cache from disk
        """
        try:
            cache_file = self._get_cache_file_path(platform_key)
            
            if os.path.exists(cache_file):
                with open(cache_file, 'rb') as f:
                    return pickle.load(f)
            
        except Exception as e:
            print(f"Failed to load cache: {e}")
        
        return None
    
    def _load_cache(self):
        """
        Load all cache into memory on startup
        """
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                platform_key = filename.replace('.cache', '')
                cached = self._load_platform_cache(platform_key)
                
                if cached and not self._is_expired(cached):
                    self.memory_cache[platform_key] = cached
    
    def _is_expired(self, cached: CachedPlatform) -> bool:
        """
        Check if cache entry is expired
        """
        try:
            expiry = datetime.fromisoformat(cached.expiry_timestamp)
            return datetime.now() > expiry
        except:
            return True
    
    def get_or_discover(self, 
                       platform_name: str,
                       discovery_func: callable) -> Optional[CachedPlatform]:
        """
        Get from cache or discover if not cached
        """
        # Try to get from cache
        cached = self.get(platform_name)
        
        if cached:
            print(f"✅ Using cached data for {platform_name}")
            return cached
        
        # Discover if not cached
        print(f"🔍 Discovering {platform_name} (not in cache)")
        
        try:
            # Call discovery function
            platform_info, classification, extracted_api = discovery_func(platform_name)
            
            # Cache the results
            cached = self.set(
                platform_name=platform_name,
                platform_info=platform_info,
                classification=classification,
                extracted_api=extracted_api,
                quality_score=self._calculate_quality_score(platform_info, extracted_api)
            )
            
            return cached
            
        except Exception as e:
            print(f"❌ Discovery failed: {e}")
            return None
    
    def _calculate_quality_score(self, 
                                platform_info: Dict[str, Any],
                                extracted_api: Dict[str, Any]) -> float:
        """
        Calculate quality score for cached data
        """
        score = 0.0
        
        # Check platform info completeness
        if platform_info.get('api_docs_url'):
            score += 20
        if platform_info.get('openapi_spec_url'):
            score += 30
        if platform_info.get('auth_method', {}).get('type') != 'unknown':
            score += 20
        
        # Check extracted API info
        endpoints = extracted_api.get('endpoints', [])
        if len(endpoints) > 0:
            score += 10
        if len(endpoints) > 10:
            score += 10
        if len(endpoints) > 50:
            score += 10
        
        return min(100, score)


# Test function
def test_cache():
    """Test the platform knowledge cache"""
    cache = PlatformKnowledgeCache(cache_dir="/tmp/test_cache")
    
    # Test data
    test_platform_info = {
        'name': 'test_api',
        'base_url': 'https://api.test.com',
        'api_docs_url': 'https://docs.test.com'
    }
    
    test_classification = {
        'platform_type': 'messaging',
        'input_port_name': 'message_data'
    }
    
    test_api = {
        'endpoints': [
            {'path': '/messages', 'method': 'POST'},
            {'path': '/users', 'method': 'GET'}
        ]
    }
    
    # Test caching
    print("📦 Testing cache operations...")
    
    # Set cache
    cached = cache.set(
        platform_name='test_api',
        platform_info=test_platform_info,
        classification=test_classification,
        extracted_api=test_api,
        quality_score=75.0
    )
    
    print(f"✅ Cached platform: {cached.platform_name}")
    
    # Get from cache
    retrieved = cache.get('test_api')
    if retrieved:
        print(f"✅ Retrieved from cache: {retrieved.platform_name}")
        print(f"   Access count: {retrieved.access_count}")
    
    # List cached platforms
    platforms = cache.list_cached_platforms()
    print(f"\n📋 Cached platforms: {len(platforms)}")
    for p in platforms:
        print(f"   - {p['name']} (score: {p['quality_score']}, accessed: {p['access_count']})")
    
    # Get statistics
    stats = cache.get_statistics()
    print(f"\n📊 Cache statistics:")
    print(f"   Total cached: {stats['total_cached']}")
    print(f"   Memory cached: {stats['memory_cached']}")
    print(f"   Disk size: {stats['disk_size_mb']} MB")
    
    # Clear test cache
    cache.clear_all()
    print(f"\n🗑️ Cache cleared")
    
    return cache


if __name__ == "__main__":
    test_cache()