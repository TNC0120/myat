"""
加密解密工具类
支持MD5、AES加密
"""
import hashlib
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from config.settings import settings


class CryptoHelper:
    """加密解密工具类"""
    
    @staticmethod
    def md5(text: str) -> str:
        """
        MD5加密
        :param text: 待加密文本
        :return: MD5加密后的字符串
        """
        if not text:
            return ""
        
        md5_obj = hashlib.md5()
        md5_obj.update(text.encode('utf-8'))
        return md5_obj.hexdigest()
    
    @staticmethod
    def sha256(text: str) -> str:
        """
        SHA256加密
        :param text: 待加密文本
        :return: SHA256加密后的字符串
        """
        if not text:
            return ""
        
        sha256_obj = hashlib.sha256()
        sha256_obj.update(text.encode('utf-8'))
        return sha256_obj.hexdigest()
    
    @staticmethod
    def aes_encrypt(text: str, key: str = None, iv: str = None) -> str:
        """
        AES加密（CBC模式）
        :param text: 待加密文本
        :param key: 密钥（16/24/32字节）
        :param iv: 初始向量（16字节）
        :return: Base64编码的加密字符串
        """
        if not text:
            return ""
        
        # 使用配置中的密钥
        key = key or settings.crypto_config['aes_key']
        iv = iv or settings.crypto_config['aes_iv']
        
        # 确保密钥和IV长度正确
        key = key.encode('utf-8')
        iv = iv.encode('utf-8')
        
        # 创建AES加密器
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        # 填充并加密
        padded_text = pad(text.encode('utf-8'), AES.block_size)
        encrypted = cipher.encrypt(padded_text)
        
        # Base64编码
        return base64.b64encode(encrypted).decode('utf-8')
    
    @staticmethod
    def aes_decrypt(encrypted_text: str, key: str = None, iv: str = None) -> str:
        """
        AES解密（CBC模式）
        :param encrypted_text: Base64编码的加密文本
        :param key: 密钥（16/24/32字节）
        :param iv: 初始向量（16字节）
        :return: 解密后的明文
        """
        if not encrypted_text:
            return ""
        
        # 使用配置中的密钥
        key = key or settings.crypto_config['aes_key']
        iv = iv or settings.crypto_config['aes_iv']
        
        # 确保密钥和IV长度正确
        key = key.encode('utf-8')
        iv = iv.encode('utf-8')
        
        # Base64解码
        encrypted = base64.b64decode(encrypted_text)
        
        # 创建AES解密器
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        # 解密并去除填充
        decrypted = cipher.decrypt(encrypted)
        unpadded_text = unpad(decrypted, AES.block_size)
        
        return unpadded_text.decode('utf-8')
    
    @staticmethod
    def generate_sign(params: dict, secret_key: str = "") -> str:
        """
        生成签名（常用于接口签名验证）
        规则：将参数按key排序后拼接，加上secret_key，然后MD5加密
        :param params: 参数字典
        :param secret_key: 密钥
        :return: 签名字符串
        """
        if not params:
            return ""
        
        # 按key排序
        sorted_params = sorted(params.items(), key=lambda x: x[0])
        
        # 拼接参数
        param_str = '&'.join([f"{k}={v}" for k, v in sorted_params])
        
        # 添加密钥
        sign_str = f"{param_str}&key={secret_key}"
        
        # MD5加密
        return CryptoHelper.md5(sign_str).upper()


# 创建全局实例
crypto = CryptoHelper()
